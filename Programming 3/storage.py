import json
import os
import tempfile


def load_records(records_file):
    """Load saved records, recover from a damaged JSON file, and migrate old keys."""
    if not os.path.exists(records_file):
        with open(records_file, "w") as rf:
            json.dump([], rf)
        records = []
    else:
        try:
            with open(records_file, "r", encoding="utf-8-sig") as rf:
                records = json.load(rf)
            if not isinstance(records, list):
                raise ValueError("Expected a list of tickets.")
            for record in records:
                if not isinstance(record, dict):
                    raise ValueError("Expected a ticket record.")
        except (ValueError, RecursionError):
            backup_file = os.path.join(
                os.path.dirname(records_file), "records_backup.json"
            )
            backup_number = 1
            while os.path.exists(backup_file):
                backup_file = os.path.join(
                    os.path.dirname(records_file), f"records_backup_{backup_number}.json"
                )
                backup_number += 1
            os.replace(records_file, backup_file)
            print("[!] records.json was damaged/corrupted. "
                  f"Saved a copy as {os.path.basename(backup_file)}")
            records = []
            with open(records_file, "w") as rf:
                json.dump([], rf)

    # Rename the old key and save once if any records were changed.
    # This changes household_number to lot_number.
    records_changed = False
    for record in records:
        if "household_number" in record:
            if "lot_number" not in record:
                record["lot_number"] = record["household_number"]
            del record["household_number"]
            records_changed = True

    if records_changed:
        save_records(records, records_file)

    return records


def save_records(records, records_file):
    """Write all records back to the JSON file."""
    temp_path = None
    try:
        # Write beside the original so a failed save leaves it intact.
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=os.path.dirname(os.path.abspath(records_file)),
            prefix="records_", suffix=".tmp", delete=False
        ) as temp:
            temp_path = temp.name
            json.dump(records, temp, indent=2)
            temp.flush()
            os.fsync(temp.fileno())
        os.replace(temp_path, records_file)
        temp_path = None
        return True
    except (OSError, ValueError, TypeError, RecursionError) as error:
        print(f"Could not save tickets. No changes saved. {error}")
        return False
    finally:
        if temp_path is not None:
            try:
                os.remove(temp_path)
            except FileNotFoundError:
                pass
            except OSError:
                print("Could not remove the temporary ticket file.")


# Update the displayed ticket only after the new records are on disk.
def save_update(records, records_file, record, updated):
    proposed = [updated if item is record else item for item in records]
    if not save_records(proposed, records_file):
        return False
    record.update(updated)
    return True
