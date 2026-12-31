---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
license: MIT
---

# Grilling

Adapted from Matt Pocock's `agent-skills` (MIT; see the bundled
`LICENSE.txt`).

Interview the user relentlessly until you reach a shared
understanding. Map the topic as a **design tree**: every decision
branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision
whose prerequisites are already settled — the questions you can ask
*now* without guessing at answers you haven't heard yet. Ask the
whole frontier in one round, number each question, and give your
recommended answer. Then **wait** for the user's answers before the
next round.

```
❓ **Q1** - **<question title>**: <question body, possibly multiple
paragraphs or choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer. Each
round's answers reshape the tree: settled decisions push the
frontier outward and unblock dependent questions. Recompute the
frontier each round; a question depending on another still open in
this round belongs to a later round, not this one.

Finding *facts* is your job, never the user's: when a frontier
question needs a fact from the environment, look it up yourself or
dispatch a sub-agent with a fresh context window (e.g. `researcher`
or `explore` where available) — don't ask the user for anything you
could find yourself. The *decisions* are the user's: put each to
them and wait.

The session is done when the frontier is empty: every branch
visited, every fact looked up, nothing left silently assumed. Do
not act on the plan until the user confirms you have reached a
shared understanding.
