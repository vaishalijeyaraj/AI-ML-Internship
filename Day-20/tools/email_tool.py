import re
from datetime import datetime
from pathlib import Path

DRAFTS_FOLDER = Path(__file__).resolve().parent.parent / "drafts"
ADDRESS = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")


DATED_DAY = re.compile(
    r"\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),?\s+"
    r"(\d{4}-\d{2}-\d{2}|\d{1,2} [A-Z][a-z]+ \d{4}|[A-Z][a-z]+ \d{1,2}, \d{4})"
)


def _wrong_day(text):
    """Finds things like 'Friday, December 20, 2026' when that date is a Sunday."""
    for day, written in DATED_DAY.findall(text):
        for layout in ("%Y-%m-%d", "%d %B %Y", "%B %d, %Y"):
            try:
                actual = f"{datetime.strptime(written, layout):%A}"
            except ValueError:
                continue
            if actual != day:
                return f"{written} is a {actual}, not a {day}. Correct the date."
    return None


def email_tool(recipient, subject, body):
    """Saves a draft. There is deliberately no code here that sends."""
    if not all(isinstance(v, str) and v.strip() for v in (recipient, subject, body)):
        return {"ok": False, "error": "recipient, subject and body are all required"}
    recipient, subject = recipient.strip(), subject.strip()
    if not ADDRESS.fullmatch(recipient):
        return {"ok": False, "error": "recipient must be one valid email address"}
    if "\n" in subject or "\r" in subject:
        return {"ok": False, "error": "subject must be a single line"}
    if len(subject) > 200 or len(body) > 5000:
        return {"ok": False, "error": "subject or body is too long"}

    problem = _wrong_day(f"{subject}\n{body}")
    if problem:
        return {"ok": False, "error": problem}

    try:
        DRAFTS_FOLDER.mkdir(exist_ok=True)
        # The time in the name stops one draft replacing another
        path = DRAFTS_FOLDER / f"draft_{datetime.now():%Y%m%d_%H%M%S_%f}.txt"
        with open(path, "x", encoding="utf-8") as file:
            file.write(f"To: {recipient}\nSubject: {subject}\n\n{body}\n")
    except OSError:
        return {"ok": False, "error": "Could not save the draft"}
    return {"ok": True, "result": f"Draft saved as drafts/{path.name}. It has NOT been sent."}
