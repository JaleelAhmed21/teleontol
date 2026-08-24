#!/usr/bin/env python3
"""
MCP Gala — the marketplace of Brains, as a one-click MCP.

Install this one MCP, and it hands you all the others. A customer describes their
business in plain English; this server surfaces the Brains that fit, and — for any
Brain whose 90-skill stock has been emanated — hands back real, calibrated
judgment at the depth asked for (Is / Can / Ought).

Built on the Teleontol Kernel (../THE-TELEONTOL-KERNEL-RUBRIC.md), read at call time.
BOUNDARY: the ontology and teleology of the business *process* — never the domain's
regulated advice (no legal / medical / financial / tax counsel).

Run:  python server.py           (stdio; add to any MCP client config)
Deps: pip install "mcp[cli]"     (see requirements.txt)
"""
import json
import pathlib
import re

from mcp.server.fastmcp import FastMCP

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent                       # the teleontol repo root
CATALOG = json.loads((HERE / "catalog.json").read_text())
BRAINS = {b["id"]: b for b in CATALOG["brains"]}
KERNEL_PATH = ROOT / "THE-TELEONTOL-KERNEL-RUBRIC.md"

STOP = set(
    "a an the and or but i we my our you your it is am are was were be to of in on at for "
    "with from into my me us do does did have has had that this these those they them as by "
    "so if then keep lose losing run got get want need help about not no yes new more most "
    "some any each our".split()
)

mcp = FastMCP("MCP Gala")


def _tokens(text: str) -> set:
    return {w for w in re.split(r"[^a-z0-9]+", text.lower()) if len(w) > 2 and w not in STOP}


def _score(brain: dict, toks: set) -> float:
    s = 0.0
    key = brain["name"].lower()
    for w in toks:
        if w in key:
            s += 3
        for tag in brain["tags"]:
            if tag == w:
                s += 2.2
            elif w in tag or tag in w:
                s += 1.1
    return s


def _load_stock(brain: dict) -> list:
    if not brain.get("stock"):
        return []
    p = ROOT / brain["stock"]
    if not p.exists():
        return []
    return json.loads(p.read_text())


@mcp.tool()
def find_brains(business_case: str, limit: int = 8) -> list:
    """Describe a business in plain English; get the Brains that fit, ranked.

    This is the front door of the marketplace — the vector-space match between a
    business case and the catalogue of Brains.
    """
    toks = _tokens(business_case)
    scored = [(b, _score(b, toks)) for b in CATALOG["brains"]]
    scored = sorted((x for x in scored if x[1] > 0), key=lambda x: x[1], reverse=True)[:limit]
    if not scored:
        scored = [(b, 0.0) for b in CATALOG["brains"][:4]]
    return [
        {
            "id": b["id"],
            "name": b["name"],
            "vector": b["vector"],
            "fits": round(score, 1),
            "why": b["blurb"],
            "ready": bool(b.get("stock")),
        }
        for b, score in scored
    ]


@mcp.tool()
def get_brain(brain_id: str) -> dict:
    """Full detail on one Brain: its vector, what it does, and whether its
    90-skill stock has been emanated yet."""
    b = BRAINS.get(brain_id)
    if not b:
        return {"error": f"No Brain '{brain_id}'. Call find_brains() to discover ids."}
    stock = _load_stock(b)
    topics = sorted({s["topic"] for s in stock})
    return {
        "id": b["id"],
        "name": b["name"],
        "vector": b["vector"],
        "role": b.get("role"),
        "does": b["blurb"],
        "ready": bool(stock),
        "skills": len(stock),
        "topics": topics,
        "tiers": {"Is": "free", "Can": "pro", "Ought": "enterprise"},
    }


@mcp.tool()
def consult(brain_id: str, question: str, depth: str = "ought") -> dict:
    """Ask a Brain. Returns its calibrated judgment on your question, at the depth
    you choose: 'is' (the honest baseline), 'can' (the reachable), or 'ought' (the
    move, with its contrarian). Business process only — never regulated advice.
    """
    b = BRAINS.get(brain_id)
    if not b:
        return {"error": f"No Brain '{brain_id}'. Call find_brains() first."}
    stock = _load_stock(b)
    if not stock:
        return {
            "brain": b["name"],
            "status": "emanating",
            "note": f"{b['name']} is in the catalogue; its 90-skill stock is being "
            f"emanated from the kernel. What it will decide: {b['blurb']}",
        }
    depth = depth.lower().strip()
    if depth not in ("is", "can", "ought"):
        depth = "ought"
    toks = _tokens(question)

    def rel(skill):
        hay = (skill["topic"] + " " + skill["text"]).lower()
        return sum(1 for w in toks if w in hay)

    pool = [s for s in stock if s["depth"] == depth]
    ranked = sorted(pool, key=rel, reverse=True)
    top = [s for s in ranked if rel(s) > 0][:3] or ranked[:2]
    return {
        "brain": b["name"],
        "depth": depth,
        "tier": {"is": "free", "can": "pro", "ought": "enterprise"}[depth],
        "answers": [{"topic": s["topic"], "angle": s.get("angle"), "judgment": s["text"]} for s in top],
    }


@mcp.tool()
def markets() -> dict:
    """The shape of the marketplace: how many Brains, grouped by their vector."""
    by_vec: dict = {}
    for b in CATALOG["brains"]:
        by_vec.setdefault(b["vector"], []).append(b["name"])
    return {
        "principle": CATALOG["principle"],
        "library": CATALOG["library_price"],
        "count": len(CATALOG["brains"]),
        "by_vector": by_vec,
    }


@mcp.resource("teleontol://kernel")
def kernel() -> str:
    """The Teleontol Kernel Rubric — the plate every Brain is stamped from. Read
    at call time; sharpening it re-tunes the whole marketplace."""
    return KERNEL_PATH.read_text()


if __name__ == "__main__":
    mcp.run()
