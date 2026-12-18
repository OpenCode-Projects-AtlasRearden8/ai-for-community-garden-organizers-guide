# Community Garden Coordinator Manual

A beginner-friendly manual and static site for volunteer coordinators managing community gardens. Built by **Asdale Dynamics, LLC** — beginner-friendly AI education and practical tools.

## About

This guide helps volunteer coordinators run community gardens using only spreadsheets, group chats, and free tools. No coding, no budget, no hosting needed.

Topics covered:
- Plot assignments and member management
- Watering schedules
- Tool library tracking
- AI-assisted bylaws, harvest logs, and grant snippets
- Printable plot maps, task calendars, welcome packets
- Troubleshooting and quick reference

Published by Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC. Licensed under the MIT License.

## Usage

Clone or download this folder, then open any HTML file in your browser. No installation required.

### Option 1: Browse the site locally

```bash
# 1. Navigate to the project folder
cd ai-for-community-garden-organizers-guide

# 2. Start a local web server (Python, already installed on most systems)
python3 -m http.server 8000

# 3. Open in your browser
open http://localhost:8000/site/index.html
```

If `python3` is not available, try `python -m http.server 8000` instead.

Then navigate the site using the top menu bar. All pages link to each other with local links.

### Option 2: Read the Markdown docs

The source documentation is in `docs/` as Markdown files:

- `docs/01-getting-started.md`
- `docs/02-plot-assignments.md`
- `docs/03-water-schedules.md`
- `docs/04-tool-library.md`
- `docs/05-ai-drafting.md`
- `docs/06-printables.md`
- `docs/07-troubleshooting.md`

Open any `.md` file in a text editor or Markdown reader.

### Option 3: Use printable templates

The `templates/` folder contains HTML files you can open in any browser and print:

```bash
# Open templates directly in your browser
open templates/plot-map-template.html
open templates/task-calendar-template.html
open templates/welcome-packet-template.html
```

Edit the placeholder names and dates inside each file, then print (Ctrl+P / Cmd+P).

### Option 4: Run the tests

```bash
python3 -m pytest tests/ -v
```

Tests run offline and verify docs exist, files have content, and links work locally.

## Folder Structure

```
ai-for-community-garden-organizers-guide/
├── LICENSE                          # MIT License (Asdale Dynamics, LLC)
├── README.md                        # This file
├── idea.md                          # Project idea statement
├── STATUS.md                        # Build and verification status
├── docs/                            # Markdown source documentation
│   ├── 01-getting-started.md
│   ├── 02-plot-assignments.md
│   ├── 03-water-schedules.md
│   ├── 04-tool-library.md
│   ├── 05-ai-drafting.md
│   ├── 06-printables.md
│   └── 07-troubleshooting.md
├── site/                            # Static HTML site
│   ├── index.html                   # Site home page
│   ├── getting-started.html
│   ├── plot-assignments.html
│   ├── water-schedules.html
│   ├── tool-library.html
│   ├── ai-drafting.html
│   ├── printables.html
│   └── troubleshooting.html
├── templates/                       # Printable HTML templates
│   ├── plot-map-template.html
│   ├── task-calendar-template.html
│   └── welcome-packet-template.html
└── tests/
    └── test_docs.py
```

## Contributing

This is an open-source project from Asdale Dynamics, LLC. Contributions are welcome — fix typos, add examples, or suggest new sections. No pull requests required; just edit files locally.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.