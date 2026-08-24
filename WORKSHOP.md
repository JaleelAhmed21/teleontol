# Workshop — emanate your first Brain today

Welcome. By the end of today you will have generated a complete **Brain** — 90 skills cast
from one rubric — and pushed it to this repo. Here is the whole path.

## 0 · Get in

1. Accept the GitHub invite to **`SchoolonX/teleontol`** (check the email you were given).
2. Get the repo onto your machine, one of two ways:
   - **Clone it:** `git clone https://github.com/SchoolonX/teleontol.git`
   - **Or connect it to your Claude** (Claude Code / the GitHub connector) and point it here.
3. Open the repo in **Claude Code**. It reads `CLAUDE.md` automatically and knows what to do.

## 1 · Pick your business

Choose the one business process you'll build a Brain for. It must be a **business process**
— how something in a business *runs, is sold, is delivered, is retained, compounds* — never
the domain's regulated advice (no legal / medical / financial / tax counsel). If you're
unsure whether your idea is in bounds, ask your Claude; it has the boundary rule.

## 2 · Write the spec

Copy [`specs/TEMPLATE.md`](specs/TEMPLATE.md), fill it in — one honest paragraph about the
process as it really is. This is the **only** thing that's yours to write. Everything after
is cast by the rubric.

## 3 · Emanate the 90

Ask your Claude: *"Emanate this Brain from the kernel."* It will:
- read the plate (`THE-TELEONTOL-KERNEL-RUBRIC.md`) at call time,
- produce your **30 topics** across the four vectors,
- cast each at **Is / Can / Ought** = **90 skills**,
- and write them to `brains/<your-mark>/<brain-slug>/stock.json`.

Look at [`brains/_example-fractional-cfo/`](brains/_example-fractional-cfo/) first — that is
exactly what "done" looks like, in shape and in voice.

## 4 · Assay, then ship

Read a few of your Oughts out loud. Each one must survive its own contrarian — the counter
is one question away and must be *in the skill*. Fix the ones that only inspire. Then ship it
**on your own branch** — `main` is read-only for everyone; we review and merge:

```
git checkout -b <your-mark>/<brain-slug>
git add brains/<your-mark>/
git commit -m "Emanate <brain-slug>: 90 skills"
git push -u origin <your-mark>/<brain-slug>
```

Then open a **Pull Request** into `main`. Never push to `main` directly — it will be
rejected. We (the Director) review against the standard and merge. That review *is* the assay.

## 5 · Make your Brain speak (for the next session)

A stocked Brain is inventory; now make it *teach*. Using Claude Code and the kernel:

1. **Write the source doc.** From your spec + your stock, write one **detailed prose doc** —
   *the case for your Brain*: the wound it heals, the four vectors it moves, why it's useful.
   Model it on [`theses/the-case-for-teleontology.md`](theses/the-case-for-teleontology.md).
   Save it under your Brain folder as `case.md`.
2. **Put it in NotebookLM.** Create a notebook, add your `case.md` as the source.
3. **Generate a video and an audio** from it (explainer format is fine for teaching).
4. **Come to the next session with a 5-minute talk** on your Brain — what it is, who it's for,
   and the single sharpest *Ought* in your stock.

That is the loop you will run every day: emanate → make it speak → publish → sell.

## 6 · Then the daily motion

Your stock is inventory. From here it **publishes** — through Polypub, to all socials, every
day, every half hour — and it **sells**, everywhere the attention is. *Go to attention, give
help, get a little.* Be ubiquitous — through Gala.

---

**The one rule to remember:** you emanate Brains; you never edit the kernel. The plate is
sharpened for everyone, once a day, by the Director. Your leverage is that when it sharpens,
your whole stock sharpens with it — for free.
