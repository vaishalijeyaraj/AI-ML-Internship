from datetime import date, timedelta


def date_tool(operation, start_date=None, end_date=None, days=None):
    """Dates are written as YYYY-MM-DD. An empty start_date means today."""
    try:
        start = date.fromisoformat(start_date) if start_date else date.today()

        if operation == "today":
            today = date.today()
            return {"ok": True, "result": f"{today.isoformat()} ({today:%A})"}

        if operation == "days_between":
            if not end_date:
                return {"ok": False, "error": "end_date is required"}
            gap = date.fromisoformat(end_date) - start
            return {"ok": True, "result": gap.days}

        if operation == "add_days":
            if type(days) is not int:
                return {"ok": False, "error": "days must be a whole number"}
            new_date = start + timedelta(days=days)
            return {"ok": True, "result": f"{new_date.isoformat()} ({new_date:%A})"}

        return {"ok": False, "error": "Unknown operation"}
    except (ValueError, TypeError):
        return {"ok": False, "error": "Invalid date. Use YYYY-MM-DD"}
    except OverflowError:
        return {"ok": False, "error": "Date is out of range"}
