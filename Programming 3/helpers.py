# Labels used when displaying a ticket.
record_labels = {
    "ticket_id": "Ticket ID",
    "name": "Name",
    "block_number": "Block Number",
    "lot_number": "Lot Number",
    "contact_number": "Contact Number",
    "request_type": "Request Type",
    "description": "Description",
    "status": "Status",
    "date_created": "Date Created",
    "date_updated": "Last Updated",
}



# Ignore damaged entries when displaying an older ticket.
def readable_entries(record, field, first_key, second_key):
    entries = record.get(field, [])
    if not isinstance(entries, list):
        return []
    return [item for item in entries if isinstance(item, dict)
            and isinstance(item.get(first_key), str)
            and isinstance(item.get(second_key), str)]


# Show each recorded status and when it changed
def show_status_history(record):
    print("\n" + "STATUS HISTORY".center(70))
    print("-" * 70)

    history = readable_entries(record, "status_history", "at", "status")
    if not history:
        when = record.get("date_updated")
        if record.get("status") == "Pending":
            when = record.get("date_created")
        print(f"{str(when or 'Time unknown'):<25}  {record.get('status', 'Unknown')}")
        return
    for entry in history:
        print(f"{entry['at']:<25}  {entry['status']}")

# Show the follow-up messages staff shared with the resident.
def show_follow_ups(record):
    notes = readable_entries(record, "follow_ups", "at", "message")
    if notes:
        print("\n" + "FOLLOW-UPS".center(70))
        print("-" * 70)
        for note in notes:
            print(f"[{note['at']}]")
            print(note["message"], end="\n\n")

# Displays one ticket (used in all services).
def display_record(record, show_feedback=False):
    # Print each information field using a for loop.
    print("-" * 70)
    for key in record_labels:
        # Skip keys the ticket does not have yet (date_updated on a new ticket).
        if key in record:
            print(record_labels[key].ljust(18) + ":", record[key])
    if show_feedback:
        show_status_history(record)
        show_follow_ups(record)

        # Show the guest's rating in the admin view.
        feedback = record.get("service_feedback")
        if isinstance(feedback, dict):
            print("\nGUEST SERVICE FEEDBACK")
            print("-" * 70)
            print("Rating :", feedback.get("rating", "Unknown"), "/ 5")
            print("Comment:", feedback.get("comment") or "No comment")
            print("Date   :", feedback.get("date_added", "Unknown"))
    if show_feedback and record.get("feedback"):
        print("Feedback:")
        for entry in readable_entries(record, "feedback", "date_added", "comment"):
            print(f"  [{entry['date_added']}] {entry['comment']}")
    print("-" * 70)


# Gets input and keeps asking until the user enters a value.
def get_required_input(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("[!] This field cannot be blank. Please try again.")


# Finds a ticket using its ticket ID (linear search).
def find_ticket(records, ticket_id):
    for record in records:
        if ticket_id and record.get("ticket_id") == ticket_id:
            return record
    return None


# Checks if a lot already has an unfinished request of the same type.
def find_active_request(records, block_number, lot_number, request_type, description):
    for record in records:
        if (record.get("block_number") == block_number
                and record.get("lot_number") == lot_number
                and record.get("request_type") == request_type
                and record.get("status") != "Completed"):
            # Others can include unrelated problems at the same address.
            if request_type == "Others":
                saved_description = str(record.get("description") or "")
                if saved_description.strip().casefold() != description.strip().casefold():
                    continue
            return record
    return None


# Returns only the statuses that move the request forward.
def get_allowed_statuses(current_status):
    if current_status == "Pending":
        return ["Ongoing", "Completed"]
    elif current_status == "Ongoing":
        return ["Completed"]
    else:
        return []
