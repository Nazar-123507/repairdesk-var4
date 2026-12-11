def assign_technician(ticket: dict, technician: dict) -> dict:
    if ticket.get("status") != "new" or ticket.get("technician_id") is not None:
        return {
            "assigned": False,
            "reason": "Заявка не є новою або вже має призначеного майстра",
            "ticket": ticket,
        }

    if not technician.get("active"):
        return {
            "assigned": False,
            "reason": "Майстер неактивний",
            "ticket": ticket,
        }

    if ticket.get("urgent") and not technician.get("on_call"):
        return {
            "assigned": False,
            "reason": "Для термінової заявки потрібен черговий майстер",
            "ticket": ticket,
        }

    ticket["technician_id"] = technician["id"]
    ticket["status"] = "in_progress"
    return {
        "assigned": True,
        "reason": None,
        "ticket": ticket,
    }


if __name__ == "__main__":
    cases = [
        (
            "AC-01",
            {"status": "new", "technician_id": None, "urgent": True},
            {"id": 101, "active": True, "on_call": True},
        ),
        (
            "AC-02",
            {"status": "new", "technician_id": None, "urgent": True},
            {"id": 102, "active": True, "on_call": False},
        ),
        (
            "AC-03",
            {"status": "new", "technician_id": None, "urgent": False},
            {"id": 103, "active": True, "on_call": False},
        ),
        (
            "AC-04",
            {"status": "new", "technician_id": None, "urgent": True},
            {"id": 104, "active": False, "on_call": True},
        ),
    ]

    for ac_id, ticket_data, tech_data in cases:
        result = assign_technician(ticket_data, tech_data)
        print(f"{ac_id}: {result}")