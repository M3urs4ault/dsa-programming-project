# Campus Fountain Monitor and Water Relief Ticketing System

**Group Syncrew · Data Structures and Algorithms and Programming 3 · First-semester final projects**

This repository contains two independent Python applications. The **School Drinking Fountain Monitor** helps students locate campus fountains and review recorded tests. The **Water Relief Ticketing System** lets households report water service problems and helps administrators track each request through completion.

Both applications run in a terminal and save records in local JSON files. The fountain monitor also includes an interactive desktop map. Each application has its own accounts, records, and entry point.

| Course | Application | Start here |
| --- | --- | --- |
| Data Structures and Algorithms | [School Drinking Fountain Monitor](#school-drinking-fountain-monitor) | [main.py](Data%20Structures%20and%20Algorithms/main.py) |
| Programming 3 | [Water Relief Ticketing System](#water-relief-ticketing-system) | [water_relief_system.py](Programming%203/water_relief_system.py) |

## Quick start

Both projects specify **Python 3.14 or later**. The commands below use [uv](https://docs.astral.sh/uv/getting-started/installation/) to manage the Python environment. For the interactive map, use a desktop Python installation with Tkinter and a graphical display.

Clone the repository once.

```sh
git clone https://github.com/jrmy-ddr/DSA-and-PROGRAMMING-final-project.git
cd DSA-and-PROGRAMMING-final-project
```

Choose one of the following command blocks. Each starts from the repository root.

### Run the fountain monitor

```sh
cd "Data Structures and Algorithms"
uv run main.py
```

The project includes a lockfile for Pillow, the image library used by the map. To check Tkinter support, run `uv run python -m tkinter` in this folder. A small test window should open.

### Run the ticketing system

```sh
cd "Programming 3"
uv run water_relief_system.py
```

This application uses only the Python standard library. With Python 3.14 or later already installed, you can also run `python water_relief_system.py` from the same folder.

> [!IMPORTANT]
> Use fictional names, contact details, and passwords for demonstrations. The programs write to local files inside this repository. Review `git status` before committing to avoid publishing personal information or account changes.

## School Drinking Fountain Monitor

### Explore the campus as a student

1. Select **Student → View Student Dashboard**. No login is required.
2. Choose **Search by ID or Location** and enter `lounge`. The search should select **F-0002**.
3. Open **View Maintenance Record** or **View Active Test Results** to inspect the available records.
4. Return to the student menu and choose **Show Water Fountains Map**. Click a red pin, then select **Switch Photo** to see the second view. Close the map to return to the terminal.

| Fountain ID | Campus location | Photo previews |
| --- | --- | --- |
| `F-0001` | Main Building, first-floor entrance near the admin office | [View 1](Data%20Structures%20and%20Algorithms/dsa%20photos/fountain_1_mb_1.jpg) · [View 2](Data%20Structures%20and%20Algorithms/dsa%20photos/fountain_1_mb_2.jpg) |
| `F-0002` | Multipurpose Hall, beside the student lounge | [View 1](Data%20Structures%20and%20Algorithms/dsa%20photos/fountain_2_mph_1.jpg) · [View 2](Data%20Structures%20and%20Algorithms/dsa%20photos/fountain_2_mph_2.jpg) |

<details>
<summary>Preview the campus map</summary>

![Campus map used by the fountain monitor](Data%20Structures%20and%20Algorithms/dsa%20photos/main_map.jpeg)

</details>

### Record tests and maintenance as personnel

After signing in, personnel can enter water tests, update maintenance records, and access the same dashboard, archives, and map as students.

Each test requires **five pairs of pH and turbidity readings**. The program validates each pair, calculates the two averages using decimal arithmetic, and selects a status and recommended action.

| Measurement | Rule used by the program |
| --- | --- |
| Average pH | Between 6.5 and 8.5, inclusive |
| Average turbidity | At most 5.0 NTU |

For example, five identical pairs of pH `7.0` and turbidity `2.0` produce **Within recorded test limits**. The recommended action is **Continue routine tests and maintenance.**

These results describe the two measurements entered into the program. They cannot establish whether water is safe to drink.

### How the history works

The monitor sorts tests by date. The `max_active_test_records` setting in `settings.json` controls how many recent tests remain active per fountain. For example, with a limit of three, adding a fourth dated test moves the oldest one into the archive. Both roles can open **View Archived Tests** to retrieve older results.

## Water Relief Ticketing System

### Submit a request as a guest

1. Select **Guest Access (Create Request)**.
2. Enter a fictional name, choose a block, and enter a lot number from 1 to 36.
3. Enter a test contact number using 10 digits beginning with `9`. The prompt supplies the country prefix.
4. Describe the problem in English or Filipino. The program checks for keywords and asks you to choose a category if it finds no match or several categories.
5. Save the ticket ID shown after a successful submission.

| Sample description | Result |
| --- | --- |
| Walang tubig sa block namin. | No water supply |
| Malabo ang tubig. | Contaminated / Discolored Water |
| May tulo sa tubo. | Leak or burst pipe |
| Dirty water and a leak | Prompts the guest to choose the main problem |

**Ticket IDs** combine a category prefix, year and month, and a five-digit sequence. For example, `LP202612-00001` is the first leak or burst pipe ticket for December 2026. The other prefixes are `NW` for supply interruptions, `CW` for contaminated or discolored water, and `OT` for other concerns.

**Duplicate detection** checks the block, lot, and category against active tickets. For **Others**, the descriptions must also match after trimming surrounding spaces and ignoring case. A completed ticket no longer blocks a new report.

### Manage requests as an administrator

Administrators can view records, search or filter tickets, update requests, add feedback, review the dashboard, generate quarterly reports, and change their password.

| Current status | Allowed next status |
| --- | --- |
| Pending | Ongoing or Completed |
| Ongoing | Completed |
| Completed | No further status changes |

To test the full workflow, submit a sample request twice for the same lot and category. The second attempt should be blocked. Mark the original ticket **Completed** through the admin menu, then submit the same problem again. The new request should receive a different ID.

## Data structures and algorithms

| Technique | Where to look | How the project uses it |
| --- | --- | --- |
| Lists and dictionaries | [Fountain locations](Data%20Structures%20and%20Algorithms/fountain_locations.py) | Maps fountain IDs to locations and builds a list of records for the dashboard. |
| Linear search | [Fountain selection](Data%20Structures%20and%20Algorithms/main.py) | Checks records in order and returns the first exact ID or partial location match, ignoring case. |
| Sorting and archiving | [Test history](Data%20Structures%20and%20Algorithms/main.py) | Orders tests by date and moves older entries out of the active list. |
| Validation and aggregation | [Water quality](Data%20Structures%20and%20Algorithms/water_quality.py) | Validates five reading pairs and computes separate averages for pH and turbidity. |
| Keyword matching | [Guest requests](Programming%203/guest.py) | Normalizes punctuation and spacing before matching English and Filipino phrases. |
| Sequential scan | [Ticket IDs](Programming%203/guest.py) | Finds the highest existing sequence for a category and month, then adds one. |
| Conditional logic | [Ticket helpers](Programming%203/helpers.py) | Detects duplicate requests and restricts status changes to forward transitions. |
| Grouping and counting | [Admin reports](Programming%203/admin.py) | Summarizes quarterly requests by household and category. |

## Local files and limitations

| Application | Records | Accounts and settings |
| --- | --- | --- |
| Fountain monitor | `water_records.json` | `users.json`, `settings.json` |
| Ticketing system | `records.json` | `admin_info.json` |

These are academic prototypes. Account data lives in local JSON files, and users with file access can inspect or change it. Use a separate working copy for experiments and avoid running multiple copies against the same records.

If the map fails to open, check that Tkinter works in the selected Python environment and that the `dsa photos` folder still contains the map and all four fountain photos. If a command cannot find the entry point, check that your terminal is in the correct course folder.
