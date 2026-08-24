# Write your Brain's thesis — in 3 steps

A **12-chapter thesis** about the Brain (MCP) you're building for one business, derived from
the Teleontol Kernel Rubric, written with Claude Code. You learn the rubric by *using* it.

## The shape (why 12 chapters)

The rubric hands you the outline — you don't invent one, you derive it:

**12 chapters = your 4 vectors × 3 depths.**

|  | **Is** *(ontology · free)* | **Can** *(ontology · pro)* | **Ought** *(teleology · enterprise)* |
|---|---|---|---|
| **Acquire** (stranger → committed) | ch 1 | ch 2 | ch 3 |
| **Deliver** (promise → outcome) | ch 4 | ch 5 | ch 6 |
| **Retain** (first value → a lifetime) | ch 7 | ch 8 | ch 9 |
| **Compound** (money in → more out) | ch 10 | ch 11 | ch 12 |

The **Is/Can** chapters map the business honestly (ontology). The **Ought** chapters decide —
and each one must carry its **contrarian** (the counter is one question away) and its
**calibrated speed limit**. Rotate the **twelve angles** (5W7H) as the lens as you write, so
each chapter reads the process from a fresh side. This thesis is the skeleton of your 90-skill
stock — same bones, more detail.

---

## Step 1 — SEED: open the repo, learn the rubric, write your one-paragraph spec

Open this repo in **Claude Code** (it auto-loads `CLAUDE.md` and the plate). Then, in your own
business's terms, learn the rubric by asking for it — and seed your one variable:

> *"Read `THE-TELEONTOL-KERNEL-RUBRIC.md` and explain it to me in two minutes for my business,
> which is `<one line>`. Then help me fill in `specs/TEMPLATE.md` — one honest, slightly
> unflattering paragraph about how this process actually runs today. Business process only,
> never regulated advice."*

Save it as `brains/<your-mark>/<brain-slug>/spec.md`. **This seed is the only thing that's
yours to write. The rubric writes the rest.**

## Step 2 — CAST: turn the rubric on your business into 12 chapters

> *"Using the kernel, write my 12-chapter thesis from this spec. Structure: my four vectors
> (Acquire, Deliver, Retain, Compound), each at three depths — Is, Can, Ought. Rotate the
> twelve angles (5W7H) as the lens. Every Ought must sit inside the business process and end
> with its contrarian and a calibrated speed. End on the locked line: 'Give it a brain that
> thinks in ontology and teleology for your business.'"*

Claude reads the plate **at call time** and drafts all twelve. Watch the rubric become your
thesis. Save it as `brains/<your-mark>/<brain-slug>/case.md`.

## Step 3 — ASSAY & SHIP: make each Ought survive its contrarian, then PR

> *"Go chapter by chapter. For each Ought, give me the single question that breaks it, and the
> calibrated OK / watch / alarm speed. Cut any line that only inspires and doesn't deliver."*

That is the standard (kernel §9): a Brain that inspires but can't be argued against isn't done.
Then ship it on your own branch and open a Pull Request — `main` is read-only for everyone; the
Director's review is the final assay.

```
git checkout -b <your-mark>/<brain-slug>
git add brains/<your-mark>/ && git commit -m "Thesis: <brain-slug> (12 chapters)"
git push -u origin <your-mark>/<brain-slug>   # then open a PR
```

---

*Seed → Cast → Assay. One paragraph in; a twelve-chapter thesis out; the plate did the thinking.*
