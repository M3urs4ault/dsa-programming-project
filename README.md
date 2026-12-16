# Campus Fountain Monitor and Water Relief Ticketing System

**Group Syncrew · First-semester final projects**

This repository contains two independent Python applications. Each runs in a terminal and keeps its own accounts and records in local JSON files.

| Course | Project | What you can do |
| --- | --- | --- |
| Data Structures and Algorithms | [School Drinking Fountain Monitor](Data%20Structures%20and%20Algorithms/README.md) | Find a fountain on the campus map, review tests and record maintenance. |
| Programming 3 | [Water Relief Ticketing System](Programming%203/README.md) | Report a water problem, track a ticket and compare quarterly request totals. |

## Quick start

Both projects specify **Python 3.14 or later**. The commands below use [uv](https://docs.astral.sh/uv/getting-started/installation/) to set up each project's environment.

```sh
git clone https://github.com/jrmy-ddr/dsa-programming-project.git
cd dsa-programming-project
```

Choose one command block below. Each starts in the repository root.

### School Drinking Fountain Monitor

```sh
cd "Data Structures and Algorithms"
uv run main.py
```

Choose **Student → View Student Dashboard → Search by ID or Location** and enter `lounge`. The matching fountain is **F-0002**. To explore the interactive map, use a desktop environment with Tkinter.

[Read the fountain guide](Data%20Structures%20and%20Algorithms/README.md) for map controls, personnel tasks, test calculations and archiving.

### Water Relief Ticketing System

```sh
cd "Programming 3"
uv run water_relief_system.py
```

With Python 3.14 or later installed, you can also run `python water_relief_system.py` in that folder. The program uses only the standard library.

Choose **Guest Access → Create Request**. Try `Tumutulo ang tubo.` as the description, confirm the category and review the summary. Save the ticket ID, then choose **Track Request** and enter the ID and the same contact number.

[Read the ticketing guide](Programming%203/README.md) for a complete guest and admin rehearsal, including duplicate requests, status history and reports.

## Before a group demonstration

- Use a separate copy with fictional records and demo accounts. Each program writes changes to its own folder.
- Use one running copy of the ticketing system per records file. Two sessions can overwrite each other's changes.
- Keep the same working copy for the whole demonstration. A ticket created on one computer will only appear on another if the records are transferred.
- Review `git status` before sharing changes. Keep real contact details and passwords out of Git.

## Code to explore

| Topic | Where to look |
| --- | --- |
| Linear search and date sorting | [Fountain selection and archiving](Data%20Structures%20and%20Algorithms/main.py) |
| Decimal arithmetic and decision rules | [Reading calculations](Data%20Structures%20and%20Algorithms/water_quality.py) and [recommended actions](Data%20Structures%20and%20Algorithms/recommended_action.py) |
| Keyword matching and monthly numbering | [Guest requests](Programming%203/guest.py) |
| Duplicate detection and status transitions | [Ticket helpers](Programming%203/helpers.py) |
| Counting requests and distinct households | [Quarterly reports](Programming%203/admin.py) |
