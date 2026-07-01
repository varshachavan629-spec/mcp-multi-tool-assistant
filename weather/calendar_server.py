from mcp.server.fastmcp import FastMCP
import json
import os
from datetime import datetime, timedelta

mcp = FastMCP("Calendar")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVENT_FILE = os.path.join(BASE_DIR, "events.json")


# ---------------------------
# SAFE STORAGE FUNCTIONS
# ---------------------------

def load_events():
    """Load events safely from JSON file."""
    if not os.path.exists(EVENT_FILE):
        return []

    try:
        with open(EVENT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_events(events):
    """Save events safely to JSON file."""
    with open(EVENT_FILE, "w", encoding="utf-8") as f:
        json.dump(events, f, indent=4)


# ---------------------------
# HELPERS
# ---------------------------

def get_event_datetime(event):
    """Convert event date + time into datetime."""
    return datetime.strptime(
        f"{event['date']} {event['time']}",
        "%Y-%m-%d %H:%M"
    )


def get_busy_intervals(events, date):
    """Get busy time ranges for a given date."""

    busy = []

    for e in events:
        if e.get("date") != date:
            continue

        try:
            start = get_event_datetime(e)
            end = start + timedelta(hours=1)
            busy.append((start, end))
        except:
            continue

    busy.sort(key=lambda x: x[0])
    return busy


# ---------------------------
# CORE FEATURES
# ---------------------------

@mcp.tool()
def add_event(title: str, date: str, time: str, description: str = "") -> str:
    """Add a new calendar event."""

    try:
        datetime.strptime(date, "%Y-%m-%d")
        datetime.strptime(time, "%H:%M")
    except ValueError:
        return "Invalid date or time format. Use YYYY-MM-DD and HH:MM"

    events = load_events()

    events.append({
        "title": title,
        "date": date,
        "time": time,
        "description": description
    })

    save_events(events)

    return f"Event '{title}' added successfully."


@mcp.tool()
def list_events() -> list:
    """List all events."""
    return load_events()


@mcp.tool()
def events_on(date: str) -> list:
    """Get events for a specific date."""
    return [e for e in load_events() if e.get("date") == date]


@mcp.tool()
def delete_event(title: str) -> str:
    """Delete event by title."""

    events = load_events()

    updated = [
        e for e in events
        if e.get("title", "").lower() != title.lower()
    ]

    if len(updated) == len(events):
        return "Event not found."

    save_events(updated)
    return "Event deleted successfully."


# ---------------------------
# SMART FEATURES
# ---------------------------

@mcp.tool()
def today_events() -> list:
    """Get today's events."""
    today = datetime.now().strftime("%Y-%m-%d")
    return [e for e in load_events() if e.get("date") == today]


@mcp.tool()
def upcoming_events() -> list:
    """Get all events sorted by date/time."""

    def sort_key(e):
        return f"{e.get('date', '')} {e.get('time', '')}"

    return sorted(load_events(), key=sort_key)


@mcp.tool()
def search_events(keyword: str) -> list:
    """Search events by title or description."""

    keyword = keyword.lower()
    events = load_events()

    return [
        e for e in events
        if keyword in e.get("title", "").lower()
        or keyword in e.get("description", "").lower()
    ]


@mcp.tool()
def find_free_slots(
    date: str = "",
    duration_minutes: int = 30,
    start_hour: int = 9,
    end_hour: int = 18
) -> list:
    """Find free slots for a given date. If no date is provided, use today or the next scheduled date."""

    events = load_events()

    # If no date is provided, choose one automatically
    if not date:
        today = datetime.now().strftime("%Y-%m-%d")

        dates = sorted(set(e["date"] for e in events))

        if today in dates:
            date = today
        elif dates:
            date = dates[0]
        else:
            date = today

    busy = get_busy_intervals(events, date)

    day_start = datetime.strptime(
        f"{date} {start_hour:02d}:00",
        "%Y-%m-%d %H:%M"
    )
    day_end = datetime.strptime(
        f"{date} {end_hour:02d}:00",
        "%Y-%m-%d %H:%M"
    )

    free_slots = []
    current = day_start

    for start, end in busy:

        while current + timedelta(minutes=duration_minutes) <= start:
            free_slots.append({
                "start": current.strftime("%H:%M"),
                "end": (current + timedelta(minutes=duration_minutes)).strftime("%H:%M")
            })
            current += timedelta(minutes=duration_minutes)

        if end > current:
            current = end

    while current + timedelta(minutes=duration_minutes) <= day_end:
        free_slots.append({
            "start": current.strftime("%H:%M"),
            "end": (current + timedelta(minutes=duration_minutes)).strftime("%H:%M")
        })
        current += timedelta(minutes=duration_minutes)

    return {
        "date": date,
        "free_slots": free_slots
    }


@mcp.tool()
def suggest_best_slot(duration_minutes: int = 30) -> dict:
    """Analyze all events and suggest the best available slot."""

    events = load_events()

    if not events:
        return {
            "message": "No events found in the calendar."
        }

    # Get unique dates in sorted order
    dates = sorted(set(event["date"] for event in events))

    best_slot = None

    for date in dates:

        result = find_free_slots(date, duration_minutes)
        slots = result["free_slots"]

        if not slots:
            continue

        for slot in slots:

            hour = int(slot["start"].split(":")[0])

            # Score slots (Morning > Afternoon > Evening)
            if 9 <= hour < 12:
                score = 3
            elif 12 <= hour < 16:
                score = 2
            else:
                score = 1

            if best_slot is None or score > best_slot["score"]:
                best_slot = {
                    "date": date,
                    "start": slot["start"],
                    "end": slot["end"],
                    "score": score
                }

    if best_slot is None:
        return {
            "message": "No free slots available."
        }

    return {
        "recommended_date": best_slot["date"],
        "best_start": best_slot["start"],
        "best_end": best_slot["end"],
        "reason": "Morning slots are preferred for productivity."
    }

# ---------------------------
# RUN SERVER
# ---------------------------

if __name__ == "__main__":
    mcp.run()
    