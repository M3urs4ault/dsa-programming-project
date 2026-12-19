# Water Relief Ticketing System

[Group Syncrew](../README.md) · Programming 3 · First-semester final project

Residents report water problems and track their requests. Administrators update tickets, record completed work and compare the number of requests with the number of households affected.

## When a report fits two categories

[Jeremy Adduru](https://github.com/M3urs4ault) was Syncrew’s main programmer for the terminal menus and ticketing logic. The category suggestion helps residents name the problem, but a single sentence can describe two issues.

<details>
<summary>Screenshot of the portfolio classification example</summary>

![Dirty water and a leak matches both categories and asks the resident to choose](https://m3urs4ault.github.io/docs/water-relief.png)

[Try the sample reports](https://m3urs4ault.github.io/#projects) without creating a ticket.

</details>

**Check the suggestion.** Compare `May tulo sa tubo.` with `Dirty water and a leak`. The first should suggest a leak. The second should ask for a choice. Letting the resident decide avoids silently prioritizing whichever phrase the program finds first.

Phrase matching can miss unfamiliar wording. A next step is to test spelling variations and reports that switch between Filipino and English.

## Run the program

Use **Python 3.14 or later**. The program uses only the Python standard library. From the repository root, run the following commands.

```sh
cd "Programming 3"
python water_relief_system.py
```

If you use uv, run `uv run water_relief_system.py` from this folder. Choose **1 · Guest Access**, **2 · Admin Access** or **3 · Exit**.

## Create and track a request

1. Choose **Guest Access → Create Request**. Enter a fictional name, select Block 10 and enter lot `007`. The program stores it as `7`. Valid lots range from 1 to 36.
2. Enter the ten digits after `+63`, starting with `9`. Use a demo number and keep it for tracking.
3. Enter `Tumutulo ang tubo.` and confirm **Leak or burst pipe**. If the suggestion is wrong, enter **N** and select another category.
4. Review the summary. Choose **1** to confirm, **2** to edit a field or **3** to cancel. Editing the description runs the category check again.
5. Save the highlighted **ticket ID** before pressing Enter. Choose **Track Request** and enter that ID and the same contact number.

A matching pair displays the current status, recorded status history and any resident follow-ups for completed work. Internal feedback stays in the admin view. Knowing a phone number does not prove ownership of the phone.

### Rate a completed request

After tracking a completed ticket, choose a rating from **1** (very dissatisfied) to **5** (very satisfied). You can leave the comment blank. Enter **X** to skip and return later. Each ticket accepts one saved rating.

Admins can see the rating, optional comment and submission time in **View Records** and **Search / Filter Tickets**. Submitting feedback leaves the ticket status and history unchanged.

### Categories and ticket IDs

| Description | Suggested category | Prefix |
| --- | --- | --- |
| Walang tubig sa block namin. | No water supply | NW |
| Malabo ang tubig. | Contaminated / Discolored Water | CW |
| May tulo sa tubo. | Leak or burst pipe | LP |
| Weak pressure | Choose manually, for example Others | OT if selected |

The program checks English and Filipino phrases. When no category matches or multiple categories match, such as `dirty water and a leak`, the guest chooses the main problem.

`LP202612-00001` means the first leak ticket for December 2026. Each category has its own monthly sequence. The number uses at least five digits, so `99999` advances to `100000`.

A Pending or Ongoing ticket blocks another request for the same block, lot and category. For **Others**, the descriptions must also match after trimming outer spaces and ignoring capitalization. Completing a ticket allows another report while preserving the original history.

## Manage tickets

Sign in with a demo administrator account. The program asks for both username and password before reporting invalid credentials. After three failed attempts it returns to the main menu.

| Admin option | What it does |
| --- | --- |
| 1 · View Records | Show all tickets or select a status. |
| 2 · Search / Filter Tickets | Search by ticket ID, partial name, block, lot, request type or status. |
| 3 · Update Request | Move Pending to Ongoing or Completed, or Ongoing to Completed. Record the time of each change. |
| 4 · Add Feedback / Follow-up | Add internal feedback. For a completed ticket, staff may also post a resident-visible follow-up without changing its status. |
| 5 · Dashboard | Show current-quarter requests, distinct households and category totals. |
| 6 · Quarterly Report | Select a year and quarter. See all tied leading classified categories. |
| 7 · Change Password | Verify the current password and confirm a different, nonblank password. |
| 8 · Logout | Return to the main menu. |

## Rehearse a complete demonstration

Use a disposable copy with an empty ticket list and a demo admin account.

1. Create the leak ticket above. Repeat it at the same address. The duplicate should be blocked.
2. Report `walang tubig` at that address. The second category should receive its own ticket ID.
3. Sign in as admin. Move the leak ticket to Ongoing, add an internal comment and mark it Completed. Use option 4 to add a resident follow-up such as “Replaced the leaking fitting.”
4. Compare the dashboard and the current quarterly report. Expect **two requests, one household** and a tie between the two categories. Reports use the creation date, so completing a ticket later does not move it into a different quarter.
5. Log out, exit and relaunch the program. Track the leak ticket as a guest. The history and follow-up should appear. The internal comment should stay private.

## Code and local data

| File | Responsibility |
| --- | --- |
| [water_relief_system.py](water_relief_system.py) | Main menu and paths to local data |
| [guest.py](guest.py) | Input validation, categories, review, monthly IDs, confirmation and tracking |
| [admin.py](admin.py) | Login, search, updates, feedback, reports and password changes |
| [helpers.py](helpers.py) | Record display, duplicate checks, ticket lookup and allowed status changes |
| [storage.py](storage.py) | JSON loading, recovery, older record migration and saving |

Tickets are stored in `records.json`. If the file is missing, the program starts with an empty list. If the file cannot be parsed as a list of ticket objects, the program keeps a numbered backup when needed and starts a fresh list. Check the backup before entering replacement records.

Updates go to a temporary file before replacing the saved records. Run one copy at a time because separate sessions can overwrite one another's changes. Administrator accounts are stored in `admin_info.json` with plaintext passwords. Use fictional data and demo credentials only.
