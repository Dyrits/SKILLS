# Productivity

Human-facing workflows you run, not about code. Skills sit flat in this folder; the groupings below are reading order, not directories.

## Sharpening

Understanding built or repaired in conversation.

- **[re-explain](./skills/re-explain/SKILL.md)**: Fire this the moment a message does not land. The agent explains it again with missing context, in your language, using your glossary's vocabulary.
- **[dig-deeper](./skills/dig-deeper/SKILL.md)**: Understand how or why something works by asking why of each sourced answer until bedrock, showing every layer.
- **[illustrate](./skills/illustrate/SKILL.md)**: Explain the current topic with the smallest useful diagram, code sketch, or focused HTML artifact.

## Transport

Work moving across session boundaries.

- **[hand-off](./skills/hand-off/SKILL.md)**: Write the current session's work into a self-contained, versioned handoff document in `.agents/handoffs/`, pointed to from `AGENTS.md`.

## Procedures

Recurring routines and one-off procedures, designed, improved, or walked through.

- **[design-workflow](./skills/design-workflow/SKILL.md)**: Turn recurring work loops into implementable workflow specifications.
- **[optimize-process](./skills/optimize-process/SKILL.md)**: Estimate what a change to a recurring process would save, counting agent runtime, human attention, and waiting separately.
- **[walk-through](./skills/walk-through/SKILL.md)**: Generate a guided script (a wizard) for steps only a human can perform.

## Parallel work

One task fanned out across agents.

- **[swarm](./skills/swarm/SKILL.md)**: Divide a task into independent pieces and run them in parallel on fast, low-cost agents you select, then merge and spot-check the reports.

## Outbound

Results leaving the session for other people or services.

- **[publish-message](./skills/publish-message/SKILL.md)**: Publish established conclusions to any connected service, adapted to its conventions, after approval of exact text and destination.

## Ungrouped

- **[teach](./skills/teach/SKILL.md)**: Teach the user a new skill or concept over multiple sessions, using the current directory as a stateful teaching workspace.
- [write-for-agents](./skills/write-for-agents/SKILL.md): Write agent instructions with clear steps, completion criteria, and references.
- [unslop](./skills/unslop/SKILL.md): Edit prose to remove filler and recurring AI writing patterns.
- [memorize](./skills/memorize/SKILL.md): File lessons where the next agent will look, and recall them before redoing work, including saved scripts.
