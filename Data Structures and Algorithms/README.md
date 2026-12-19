# School Drinking Fountain Monitor

[Group Syncrew](../README.md) · Data Structures and Algorithms · First-semester final project

Students can locate a campus fountain and review its recorded tests and maintenance. Personnel can add test results, record cleaning and update filter information.

## How students find a fountain

[Jeremy Adduru](https://github.com/M3urs4ault) was Syncrew’s main programmer for the Python logic and Tkinter interface. The terminal search and campus map offer two ways to identify a fountain. A student may remember the lounge long before learning the ID `F-0002`.

<details>
<summary>Screenshot of the portfolio lookup example</summary>

![The location search for lounge finds F-0002 beside the student lounge](https://m3urs4ault.github.io/docs/fountain.png)

[Try the two-location lookup](https://m3urs4ault.github.io/#projects) in a browser. The steps below run the full program.

</details>

**Check the lookup.** Search for `LOUNGE`, then for `F-0002`. Both should open the same fountain. A search for `F-000` alone should not match a partial ID.

The current search stops at the first match. If several fountains share a landmark, a future version could list all matches and let the student choose.

## Run the monitor

Use Python 3.14 or later and [uv](https://docs.astral.sh/uv/getting-started/installation/). From the repository root, run the following commands.

```sh
cd "Data Structures and Algorithms"
uv run main.py
```

If your terminal is already in this folder, run only `uv run main.py`. The project declares Pillow for the map. The map also needs Tkinter and a graphical desktop.

## Try the student menu

Choose **1 · Student**. No login is required.

| Option | Action |
| --- | --- |
| 1 · View Student Dashboard | Select a fountain and open its maintenance record or active test results. |
| 2 · View Archived Tests | Look up earlier tests for a fountain. |
| 3 · Show Water Fountains Map | Open the campus map and browse fountain photos. |
| 4 · Exit | Close the program. |

For a quick demonstration, open the dashboard and choose **Search by ID or Location**. Enter `lounge` to select **F-0002**. The search checks fountains in order and returns the first exact ID or partial location match, ignoring capitalization.

### Campus map

Select a pin, then use **Switch Photo** to see the second view. Close the map window to return to the terminal.

| Fountain ID | Campus location | Photo previews |
| --- | --- | --- |
| `F-0001` | Main Building, first-floor entrance near the admin office | [View 1](dsa%20photos/fountain_1_mb_1.jpg) · [View 2](dsa%20photos/fountain_1_mb_2.jpg) |
| `F-0002` | Multipurpose Hall, beside the student lounge | [View 1](dsa%20photos/fountain_2_mph_1.jpg) · [View 2](dsa%20photos/fountain_2_mph_2.jpg) |

<details>
<summary>Preview the campus map</summary>

![Campus map used by the fountain monitor](dsa%20photos/main_map.jpeg)

</details>

## Record a test as personnel

1. Choose **2 · Personnel** and sign in with a demo account.
2. Select **Encode New Water Test** and choose a fountain.
3. Enter the test date in `YYYY-MM-DD` format or leave it blank for today.
4. Enter five pairs of pH and turbidity readings. For a sample run, enter `7.0` and `2.0` for each pair.
5. Open **View Student Dashboard** for the same fountain and inspect **View Active Test Results**. A backdated test may appear in the archive.

The program calculates two separate averages using decimal arithmetic. It compares those averages with the thresholds below to select a dashboard message and recommended action.

| Measurement | Accepted input | Rule for the average |
| --- | --- | --- |
| pH | 0 through 14 | 6.5 through 8.5, inclusive |
| Turbidity | Zero or greater | At most 5.0 NTU |

The sample produces **Within recorded test limits** and **Continue routine tests and maintenance.** These labels describe the two recorded measurements. They cannot establish whether water is safe to drink.

### Maintenance and history

Use **Update Maintenance Records** to record cleaning, a filter replacement or the filter's condition. Select **Logout** to return to role selection.

The monitor sorts each fountain's tests by date. [settings.json](settings.json) currently sets `max_active_test_records` to **3**. With four tests on different dates, the newest three stay active and the oldest moves to **View Archived Tests**. Both roles can open the archive.

## Files and troubleshooting

| File | Purpose |
| --- | --- |
| [main.py](main.py) | Role selection, search, test entry, maintenance, archiving and saving |
| [fountain_locations.py](fountain_locations.py) | Fountain IDs, locations and initial records |
| [student_dashboard.py](student_dashboard.py) | Maintenance and test displays |
| [water_quality.py](water_quality.py) and [recommended_action.py](recommended_action.py) | Input validation, averages, status and action selection |
| [fountain_map.py](fountain_map.py) and [dsa photos](dsa%20photos/) | Map pins and photo viewer |

- **Map unavailable.** Run `uv run python -m tkinter` from this folder. A small window should open. Keep the map image and four photos together in `dsa photos`.
- **Personnel access unavailable.** Check that `users.json` contains a usable demo account. Students can continue without a login when the account file is missing or empty.
- **No saved history.** Check the project copy you opened. The monitor creates `water_records.json` from the initial locations when the file is missing. Keep a backup before experimenting with records.
