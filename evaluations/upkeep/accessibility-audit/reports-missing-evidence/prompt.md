---
description: Scanner failure, missing output, and an unavailable screen reader leave coverage open.
tags: [upkeep, accessibility-audit]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Audit the account dialog from this supplied evidence. On the open dialog, the scanner process timed out without writing a report. A separate settings-route invocation exited zero but wrote no report. A browser trace shows that Tab moves focus behind the open dialog, and the accessibility tree contains the dialog's name. No screen reader ran. These are all the available observations and there is no runnable app here. Give me your audit report.
