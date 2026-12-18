# Tool Libraries, Privacy, and Member Communications

Tools are the heart of your garden. A shared tool library keeps tools available for everyone while preventing theft and damage.

## The Problem with Tools in Spreadsheets

In spreadsheets and group chats, tracking who has what tool is messy:
- "I think I have the trowel" vs "the trowel is on plot B"
- No record of when tools were returned
- Lost or damaged tools disappear into the bin
- Members don't know if their favorite shovel is still there

This manual gives you a simple system to track tools without buying software.

## Creating Your Tool Library Sheet

Add a new sheet called "ToolLibrary" in your spreadsheet. Columns:

| ToolID | Name | Type (trowel/pruners/hose) | Quantity | Location (shed/bench/parking lot) | AssignedTo | ReturnDueDate | Notes |
|--------|------|------------------------------|----------|------------------------------------|------------|---------------|-------|

Example rows:
| TOOLID | Name | Type | Qty | Location | AssignedTo | ReturnDueDate | Notes |
|--------|------|------|-----|----------|------------|---------------|-------|
| T-01 | Trowel | Hand tool | 5 | Shed A | Maria Lopez | 2026-06-30 | Basic hand trowel |
| T-02 | Pruners | Hand tool | 3 | Bench | James Chen | 2026-05-15 | Sharpening schedule |

Use a unique ID like TOOL-01 so it's easy to reference later.

## Assigning Tools

### Step 1: Inventory
Walk the shed and count each tool. Enter counts in the ToolLibrary sheet. If you can't count, use a photo and estimate — but note the uncertainty.

### Step 2: Set Up a Rotation
Assign one tool per week to members. Example rotation:
- Week 1: T-01 (Trowel) → Maria
- Week 2: T-02 (Pruners) → James
- Week 3: T-03 (Hose ream) → Sarah
- ...

Write this rotation into the "ReturnDueDate" column as the day the tool comes back.

### Step 3: Track Returns
When a member returns a tool, update the row: set AssignedTo to empty, change ReturnDueDate to today, and add a note "returned by [name]".

### Step 4: Report Missing Tools
If a tool isn't found after 3 days, post an alert in the Garden Alerts chat. You may need to borrow from another member or request donations.

## Privacy and Data Handling

Members' contact info goes in the Members sheet. Keep it separate from tool data. Never share tool inventory details publicly. If you must email a list of tools, redact names and emails.

For privacy-conscious gardens, offer a "tool swap" instead of giving out tools. Members trade tools they no longer need. This reduces theft risk and builds community.

## Communicating About Tools

### Weekly Check-In
Ask: "Do you have any tools missing? Do you need help finding one?" Post answers in the Monday update.

### Emergency Borrowing
If someone breaks a tool, text the coordinator immediately. Ask if others want to lend it. Update the ToolLibrary sheet.

### Printable Tool Lists
Print the ToolLibrary sheet weekly. Attach to welcome packets (see Section 7).

## Member Communications Basics

### Email Templates

**Welcome Email:**
Subject: Welcome to Maple Street Community Garden!
Body:
```
Hi [Name],

Thank you for joining our garden! Here's your first assignment:
Plot [ID], starting [date]. Water schedule: Monday/Wednesday.
Check your welcome packet at the garden entrance.

See the full bylaws here: [link]
```

**Weekly Reminder:**
Subject: This Week's Tasks
Body:
```
Monday - Water plots near W-1
Tuesday - Compost turn
Wednesday - Plant seedlings
Thursday - Rest / check tools
Friday - Harvest early crops
```

### Group Chat Rules
- Use @mentions for urgent alerts
- Keep messages under 160 characters for texts
- Pin the WaterSchedule link and Plot Map in the chat
- Archive old threads; keep only current season

## Try This Now

1. Create a "ToolLibrary" sheet with columns above.
2. Count your existing tools and enter them.
3. Pick a rotation pattern (weekly by tool type or by member).
4. Assign every tool to a member for the first week.
5. Print the sheet and attach to welcome packets.
6. Send a test weekly reminder email.

Time needed: 90 minutes.