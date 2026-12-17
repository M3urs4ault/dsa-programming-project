from datetime import datetime as dt

from helpers import (
    display_record,
    find_active_request,
    get_required_input,
    find_ticket,
    show_status_history,
    show_follow_ups
)
from storage import save_records, save_update


# Each request type has its own prefix and number sequence.
def generate_ticket_id(records, request_type, created_at):
    prefixes = {
        "No water supply": "NW",
        "Contaminated / Discolored Water": "CW",
        "Leak or burst pipe": "LP",
        "Others": "OT",
    }

    prefix = prefixes[request_type]
    year_month = created_at.strftime("%Y%m")
    start = f"{prefix}{year_month}-"
    highest_number = 0

    for record in records:
        ticket_id = record.get("ticket_id")
        if isinstance(ticket_id, str) and ticket_id.startswith(start):
            number = ticket_id[len(start):]
            if number.isdecimal() and len(number) <= 100:
                highest_number = max(highest_number, int(number))

    return f"{start}{highest_number + 1:05d}"


# Name must contain letters only (spaces, periods, and hyphens are allowed).
def get_name():
    while True:
        name = input("\nEnter your name: ").strip()
        letter_only = name.replace(" ", "").replace("-", "").replace(".", "")

        if name == "":
            print("This field cannot be blank. Please try again.")
        elif not letter_only.isalpha():
            print("Invalid Name. Use letters only (spaces, periods, and hyphens are allowed).")
        elif len(letter_only) < 2:
            print("Invalid Name. It must have at least 2 letters.")
        else:
            return name


# Choose block number from the list.
def choose_block_number():
    while True:
        print("\nChoose Block Number: ")
        print("[1] Block 10", "\n[2] Block 19", "\n[3] Block 35",
              "\n[4] Block 39A", "\n[5] Block 39B")

        choice = input("\nEnter block number: ").strip()

        if choice == "1":
            return "10"
        elif choice == "2":
            return "19"
        elif choice == "3":
            return "35"
        elif choice == "4":
            return "39A"
        elif choice == "5":
            return "39B"
        else:
            print("Invalid Block Number. Please try again")


# For lot number, digits only (1-36) are accepted.
def get_lot_number():
    while True:
        lot_number = input("\nEnter your lot number (1-36): ").strip()
        if lot_number == "":
            print("This field cannot be blank. Please try again.")
        elif not lot_number.isdecimal():
            print("Invalid Lot Number. Use Numbers only.")
        elif len(lot_number.lstrip("0")) > 2 or not 1 <= int(lot_number.lstrip("0") or "0") <= 36:
            print("Invalid Lot Number. Enter number 1-36")
        else:
            return str(int(lot_number.lstrip("0")))  # Removes leading zeros: "007" -> "7".


# Enter the 10 digits after +63, starting with 9.
def get_contact_number():
    while True:
        contact_number = input("\nEnter your contact number (+63): (e.g., 9012345677): ").strip()
        if contact_number == "":
            print("This field cannot be blank. Please try again.")
        elif (not contact_number.isdecimal() or len(contact_number) != 10
              or not contact_number.startswith("9")):
            print("Invalid Number. It must be 10 digits and start with 9.")
        else:
            return contact_number


# Automatically categorize the request based on the description
def categorize_request(description):
    text = description.lower()

    # Treat common punctuation as spaces so "leak!" matches "leak".
    for mark in ".,!?;:/()-":
        text = text.replace(mark, " ")

    text = " " + " ".join(text.split()) + " "

    keywords = {
        "No water supply": [
            "no water", "no supply", "outage", "walang tubig",
            "nawalan ng tubig",
        ],
        "Contaminated / Discolored Water": [
            "dirty", "contaminated", "discolored", "madumi",
            "putik", "malabo",
        ],
        "Leak or burst pipe": [
            "leak", "leaks", "leaking", "burst pipe", "tulo",
            "tumutulo", "basag", "butas", "sumabog", "sira",
        ],
    }

    matches = []

    for category, phrases in keywords.items():
        for phrase in phrases:
            if " " + phrase + " " in text:
                matches.append(category)
                break

    if len(matches) == 1:
        return matches[0]

    return None

# Ask the user to choose a request type.
def choose_request_type():
    while True:
        print("\nRequest Type:")
        print("[1] No water supply", "\n[2] Contaminated / Discolored Water",
              "\n[3] Leak or burst pipe", "\n[4] Others")
        choice = input("\nPlease choose a request type: ").strip()

        if choice == "1":
            return "No water supply"
        elif choice == "2":
            return "Contaminated / Discolored Water"
        elif choice == "3":
            return "Leak or burst pipe"
        elif choice == "4":
            return "Others"
        else:
            print("Invalid Choice. Please try again.")

# Let the guest accept the suggested category or choose another one.
def confirm_category(description):
    suggested = categorize_request(description)
    if suggested is None:
        return choose_request_type()

    while True:
        print("\n" + "=" * 70)
        print("CONFIRM CATEGORY".center(70))
        print("=" * 70)
        print("\nSuggested category:", suggested)
        answer = input("\nIs this correct? (Y/N): ").strip().upper()
        if answer == "Y":
            return suggested
        if answer == "N":
            return choose_request_type()
        print("\nEnter Y or N.")



# Build the new ticket with its ID, initial status and creation time.
def build_request_record(records, name, block_number, lot_number, contact_number,
                         request_type, description):
    created_at = dt.now()
    ticket_id = generate_ticket_id(records, request_type, created_at)
    date_created = created_at.strftime("%m/%d/%Y, %I:%M:%S %p")

    return {
        "ticket_id": ticket_id,
        "name": name,
        "lot_number": lot_number,
        "block_number": block_number,
        "contact_number": contact_number,
        "request_type": request_type,
        "description": description,
        "status": "Pending",
        "date_created": date_created,
        # Start the history with the time the ticket was created as Pending.
        "status_history": [{"status": "Pending", "at": date_created }],
    }

# Collect the request details without saving a ticket yet.
def collect_draft():
    draft = {
        "name": get_name(),
        "block_number": choose_block_number(),
        "lot_number": get_lot_number(),
        "contact_number": get_contact_number(),
        "description": get_required_input("\nDescribe the problem: "),
    }
    draft["request_type"] = confirm_category(draft["description"])
    return draft


# Let the guest review, edit or cancel the request before submitting it.
def review_draft(draft):
    fields = {
        "1": ("name", get_name),
        "2": ("block_number", choose_block_number),
        "3": ("lot_number", get_lot_number),
        "4": ("contact_number", get_contact_number),
        "5": ("request_type", choose_request_type),
    }
    while True:
        print("\n" + "=" * 70)
        print("REQUEST SUMMARY".center(70))
        display_record(draft)
        print("\n[1] Confirm submission")
        print("[2] Edit information")
        print("[3] Cancel request")
        choice = input("\nChoose an option: ").strip()
        if choice == "1":
            return True
        if choice == "3":
            return False
        if choice != "2":
            print("\nChoose 1, 2 or 3.")
            continue

        print("\n" + "=" * 70)
        print("EDIT REQUEST".center(70))
        print("=" * 70)
        print("\n[1] Name")
        print("[2] Block number")
        print("[3] Lot number")
        print("[4] Contact number")
        print("[5] Category")
        print("[6] Description")
        field = input("\nWhich field would you like to edit? ").strip()
        if field == "6":
            draft["description"] = get_required_input("\nNew description: ")
            draft["request_type"] = confirm_category(draft["description"])
        elif field in fields:
            key, get_value = fields[field]
            draft[key] = get_value()
        else:
            print("\nUnknown field. Returning to the summary.")



# 1. CREATE REQUEST
# Save the confirmed request only if there is no active duplicate.
def create_request(records, records_file):
    print("\n" + "=" * 70)
    print("CREATE REQUEST".center(70))
    print("=" * 70)

    draft = collect_draft()
    if not review_draft(draft):
        print("Request cancelled.")
        return

    existing = find_active_request(
        records, draft["block_number"], draft["lot_number"],
        draft["request_type"], draft["description"]
    )
    if existing is not None:
        print("This lot already has an active request for this problem.")
        return

    new_record = build_request_record(records, **draft)
    if not save_records(records + [new_record], records_file):
        return
    records.append(new_record)
    show_confirmation(new_record)


# Highlight the saved ticket ID so the guest can keep it for tracking.
def show_confirmation(record):
    print("\n" + "=" * 70)
    print("REQUEST CREATED SUCCESSFULLY!".center(70))
    print("=" * 70)
    print()
    print(f"YOUR TICKET ID: {record['ticket_id']}".center(70))
    print("\nSave this ID or take a screenshot.")
    print("To track your request, choose [2] Track Request in")
    print("Guest Access and enter this ID and your contact number.\n")

    # Leave the ID out of the summary because it appears above.
    details = record.copy()
    del details["ticket_id"]
    display_record(details)
    input("\nPress Enter to return to Guest Access...")


# Lets the guest submit a service feedback if their request is completed under the track request option
def submit_feedback(records, records_file, record):
    if "service_feedback" in record:
        print("\nFeedback was already submitted for this ticket.")
        return

    print("\n" + "=" * 70)
    print("SERVICE FEEDBACK".center(70))
    print("=" * 70)
    print("\nHow satisfied are you with the service?\n")
    print("[1] Very dissatisfied\n[2] Dissatisfied\n[3] Neutral")
    print("[4] Satisfied\n[5] Very satisfied\n[X] Skip for now")

    # Skip without saving or repeat until the rating is valid
    while True:
        choice = input("\nYour rating: ").strip().upper()
        if choice == "X":
            return
        if choice in ("1", "2", "3", "4", "5"):
            break
        print("Choose 1 to 5, or X to skip.")

    # This keeps the guest rating separate from the admin's notes/feedback
    feedback = {
        "rating": int(choice),
        "comment": input("Comment (optional): ").strip(),
        "date_added": dt.now().strftime("%m/%d/%Y, %I:%M:%S %p"),
    }
    updated = dict(record, service_feedback=feedback)
    if save_update(records, records_file, record, updated):
        print("\nThank you! Your feedback has been saved.")


# Check the ticket ID and contact number before showing progress.
def track_request(records, records_file):
    print("\n" + "=" * 70)
    print("TRACK REQUEST".center(70))
    print("=" * 70)
    ticket_id = input("\nEnter ticket ID: ").strip().upper()
    contact = get_contact_number()
    record = find_ticket(records, ticket_id)
    if not record or not ticket_id or record.get("contact_number") != contact:
        print("\nCould not verify the ticket details.")
        return

    print("\n" + "=" * 70)
    print("REQUEST DETAILS".center(70))
    print("=" * 70)
    print("\nTicket ID     :", record["ticket_id"])
    print("Current status:", record.get("status") or "Unknown")
    show_status_history(record)
    if record.get("status") == "Completed":
        show_follow_ups(record)
        submit_feedback(records, records_file, record)

# Let guests create a request, track one or return to the main menu.
def guest_menu(records, records_file):
    while True:
        print("\n" + "=" * 70)
        print("GUEST ACCESS".center(70))
        print("=" * 70)
        print("\n[1] Create Request")
        print("[2] Track Request")
        print("[3] Return to Main Menu")
        choice = input("\nChoose a service: ").strip()
        if choice == "1":
            create_request(records, records_file)
        elif choice == "2":
            track_request(records, records_file)
        elif choice == "3":
            return
        else:
            print("\nChoose 1, 2 or 3.")

