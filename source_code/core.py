import json
sessions = []
next_id = 1
FILE = "study_data.json"
def add_session(subject, topic, hours, status):
    global next_id
    if not subject.strip() or not topic.strip():
        return "Subject and topic are required."
    try:
        hours = float(hours)
        if hours <= 0:
            return "Hours must be positive."
    except ValueError:
        return "Invalid hours."
    if status not in ["Pending", "Completed"]:
        return "Invalid status."
    session = {
        "id": next_id,
        "subject": subject,
        "topic": topic,
        "hours": hours,
        "status": status
    }
    sessions.append(session)
    next_id += 1
    save_data()
    return "Session added successfully."
def get_sessions():
    return sessions
def search_sessions(keyword):
    cleaned = keyword.strip()
    if not cleaned:
        return []
    result = []
    for s in sessions:
        if cleaned.lower() in s["subject"].lower() or cleaned.lower() in s["topic"].lower():
            result.append(s)
    return result
def sort_sessions(option):
    if option == "subject":
        return sorted(sessions, key=lambda s: s["subject"])
    if option == "hours":
        return sorted(sessions, key=lambda s: s["hours"])
    if option == "status":
        return sorted(sessions, key=lambda s: s["status"])
    return sessions
def edit_session(session_id, subject, topic, hours, status):
    for s in sessions:
        if s["id"] == session_id:
            if not subject.strip() or not topic.strip():
                return "Subject and topic are required."
            try:
                hours = float(hours)
                if hours <= 0:
                    return "Hours must be positive."
            except ValueError:
                return "Invalid hours."
            if status not in ["Pending", "Completed"]:
                return "Invalid status."
            s["subject"] = subject
            s["topic"] = topic
            s["hours"] = hours
            s["status"] = status
            save_data()
            return "Session updated."
    return "Session not found."
def delete_session(session_id):
    for s in sessions:
        if s["id"] == session_id:
            sessions.remove(s)
            save_data()
            return "Session deleted."
    return "Session not found."
def total_hours():
    total = 0
    for s in sessions:
        total += s["hours"]
    return total
def completed_hours():
    total = 0
    for s in sessions:
        if s["status"] == "Completed":
            total += s["hours"]
    return total
def remaining_hours():
    return total_hours() - completed_hours()
def subject_summary():
    summary = {}
    for s in sessions:
        subject = s["subject"]
        if subject not in summary:
            summary[subject] = 0
        summary[subject] += s["hours"]
    return summary
def save_data():
    data = {"sessions": sessions, "next_id": next_id}
    try:
        with open(FILE, "w") as file:
            json.dump(data, file, indent=4)
    except OSError:
        return "Could not save data."
    return "Data saved."
def load_data():
    global sessions, next_id
    try:
        with open(FILE, "r") as file:
            data = json.load(file)
        loaded = data["sessions"]
        for s in loaded:
            if (not isinstance(s, dict)
                    or not all(k in s for k in ["id", "subject", "topic", "hours", "status"])
                    or type(s["id"]) != int
                    or not isinstance(s["subject"], str)
                    or not isinstance(s["topic"], str)
                    or not s["subject"].strip()
                    or not s["topic"].strip()
                    or isinstance(s["hours"], bool)
                    or not isinstance(s["hours"], (int, float))
                    or s["hours"] <= 0
                    or s["status"] not in ["Pending", "Completed"]):
                raise ValueError
        ids = [s["id"] for s in loaded]
        if len(ids) != len(set(ids)) or any(i <= 0 for i in ids):
            raise ValueError
        sessions = loaded
        next_id = max(data.get("next_id", 1), max(ids, default=0) + 1)
    except FileNotFoundError:
        sessions = []
        next_id = 1
    except (ValueError, KeyError, TypeError, OSError):
        sessions = []
        next_id = 1
load_data()
