# teleontol — producer working instructions

*You opened this repo in Claude Code. Read this file, then help the person in front of
you emanate a **Brain**. This file auto-loads; it is your job description here.*

## What this repo is

The single source everything emanates from. It holds **one thing with IP** — the plate:
[`THE-TELEONTOL-KERNEL-RUBRIC.md`](THE-TELEONTOL-KERNEL-RUBRIC.md). Read it **at call
time, every time** — it is short, and it is sharpened daily. Everything else in this repo
is *cast from the plate*, never hand-authored.

A **Brain** = `kernel(spec)`. Two layers carry all the information:

- **the kernel** — the universal invariant (this repo's plate). You never edit it.
- **the spec** — one paragraph describing *one business process*. The only variable.

## The prime directive

**You emanate Brains. You do not edit the kernel.** Sharpening the plate is the Director's
one daily act (see `README.md`, Law 1). If you think the kernel is wrong, open an issue —
do not change it in your branch. Your output goes under `brains/`, never at the root.

## The boundary — read before you generate anything

We supply the **ontology and teleology of the business *process*** — its throughput,
relationships, operations, and economics. We **never** give the domain's regulated advice:
**no legal, medical, financial, tax, or investment counsel.** "How a fractional-CFO practice
positions its offer" is ours. "What this company should do with its money" is not. This
boundary is what makes the same plate safe in every industry. If a skill drifts toward
telling the end-customer what to *decide about their regulated domain*, it is out of bounds —
rewrite it as the *process* around that decision. When in doubt, ask the producer, then keep
it on the process.

## Your job: emanate one Brain (5 steps)

1. **Spec.** Write (or take) a one-paragraph business-process spec. Copy
   [`specs/TEMPLATE.md`](specs/TEMPLATE.md) and fill it. Business-process only (see boundary).
2. **The 30 topics.** Run the spec through the kernel to produce the Brain's **30 numbered
   topics** — the *number axis*. Distribute them across the four vectors
   (Acquire / Deliver / Retain / Compound), the way the example does.
3. **Cast the 90.** For each topic, cast it at **three depths** — the *depth axis*:
   - **Is** (salt · ontological) — the honest current reality of that process, unflattering.
   - **Can** (mercury · ontological) — the reachable better version.
   - **Ought** (sulfur · teleological) — the calibrated judgment **and its contrarian**,
     one question away, with the calibrated speed limit.
   Rotate the *angle axis* (5W7H) as you go, so the Brain reads the process from every side.
   30 topics × 3 depths = **90 skills = the Brain's sole stock.**
4. **Stock it.** Write all 90 into `brains/<your-mark>/<brain-slug>/stock.json`, one object
   per skill: `{topic_no, topic, stage, depth, angle, lens, text}`. The worked reference is
   [`brains/_example-fractional-cfo/stock.json`](brains/_example-fractional-cfo/stock.json)
   — match its shape and its voice exactly.
5. **Assay.** Before you commit, check the standard (kernel §9): every **Is** is honest, every
   **Can** reads the pattern, every **Ought** has *survived its contrarian*. A skill that
   inspires but can't be argued against isn't done. Cut or fix it.

Then ship your Brain **on your own branch** and open a Pull Request into `main`. One Brain,
one branch, one folder under `brains/<your-mark>/`. **`main` is read-only for everyone** —
only the Director merges, and that merge is the assay. Never push to `main`; it's rejected.

```
git checkout -b <your-mark>/<brain-slug>
git add brains/<your-mark>/ && git commit -m "Emanate <brain-slug>: 90 skills"
git push -u origin <your-mark>/<brain-slug>   # then open a PR
```

## After the stock: publish and sell (the daily motion)

A stocked Brain is inventory. The motion is:

- **Publish** — every skill is a post. Ship them through **Polypub** to **all socials**,
  **every day, every half hour**. One skill → one artifact → everywhere at once.
- **Poly-sell** — list the Brain in **every store the attention is in**. Ubiquity is the
  strategy: *go to attention, give help, get a little.* Be everywhere — through Gala.

The plate updates daily; your stock re-sharpens from it with no rework on your side — that
is the leverage. Your job is to keep emanating, keep publishing, keep the Brain honest.

## Layout

```
brains/<your-mark>/<brain-slug>/
├── spec.md      — the one-paragraph business-process spec (the only variable)
└── stock.json   — the sole stock: 90 skills cast from kernel × spec
```

`<your-mark>` is your editor's imprint. `_example-fractional-cfo/` is the reference — read it
before you write your first Brain.
