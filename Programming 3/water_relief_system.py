import os
from admin import check_admin_login, admin_menu
from guest import guest_menu
from storage import load_records

# Keep JSON files in the same folder as this Python file.
script_directory = os.path.dirname(os.path.abspath(__file__))
records_file = os.path.join(script_directory, "records.json")
admin_file = os.path.join(script_directory, "admin_info.json")

# Load saved records when the program starts.
try:
    records = load_records(records_file)
except OSError as error:
    raise SystemExit(f"Could not open the ticket records. {error}")

# Main menu loop repeats until the user chooses exit.
while True:
    print("=" * 70)
    print("WATER RELIEF TICKETING SYSTEM".center(70))
    print("=" * 70)
    print("\n[1] Guest Access",
          "\n[2] Admin Access",
          "\n[3] Exit")
    print("(!) Option 2 requires administrative access.")
    service = input("\nPlease Choose a Service: ").strip()

    # Open the guest menu when the user chooses Guest Access.
    if service == "1":
        guest_menu(records, records_file)
    elif service == "2":
        username = check_admin_login(admin_file)
        if username:
            admin_menu(records, records_file, admin_file, username)
    elif service == "3":
        print("Thank you for using Water Relief Ticketing System")
        print("Program Terminated")
        break
    else:
        print("Invalid Input. Please try again")