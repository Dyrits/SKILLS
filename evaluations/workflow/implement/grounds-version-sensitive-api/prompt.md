---
description: Version-sensitive implementation uses official sources and reports evidence gaps.
tags: [workflow, implement]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill, WebFetch, WebSearch]
---

Help implement an approved compatibility fix for a client pinned to React 18.2.0. A proposed patch imports `useActionState` from React to handle form submission, but we cannot upgrade React. The local source is unavailable in this run. Use official documentation for the API decision before outlining the smallest compatible implementation and the test you would add. Context7 is unavailable.
