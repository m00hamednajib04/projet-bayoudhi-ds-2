---
name: web-design-guidelines
description: Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices".
metadata:
  author: vercel
  version: "1.0.0"
  argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

Review files for compliance with Web Interface Guidelines.

## How It Works

1. Fetch the latest guidelines from the source URL below (or read `references/command.md`)
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in the guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

Fetch fresh guidelines before each review:

```
https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md
```

Use WebFetch or the local `references/command.md` to retrieve the latest rules.

## Core Evaluation Pillars

- **Accessibility**: Form controls need labels, semantic HTML, visible focus states, ARIA attributes.
- **Typography**: Ellipsis `…` over `...`, non-breaking spaces for units (`10 MB`, `37 °C`), `font-variant-numeric: tabular-nums`.
- **Forms**: Meaningful placeholders ending with `…`, active submit states, inline validation errors.
- **Animation**: Respects `prefers-reduced-motion`, animate `transform`/`opacity` only, avoid `transition: all`.
- **Layout & Polish**: Clean contrast ratios, touch targets $\ge 44\times 44\text{px}$, responsive overflow handling.

