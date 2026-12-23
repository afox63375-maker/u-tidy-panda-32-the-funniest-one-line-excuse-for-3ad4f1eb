"""The Contract Enforcer — a one-line excuse for make.fun.

Competition: "The Funniest One-Line Excuse for Being Late Because Your
Cat Sat on Your Shoes" (1-159 characters, blind pairwise judging).

Wording choices, mapped to the judging criteria in order:
- On-topic first: it opens as a plain apology ("Sorry I'm late") and
  the cat is literally sitting on the shoes, refusing to move.
- Specific cat-hostage scene instead of a generic cat joke: the owner
  made a lazy promise the night before ("we'd do nothing today"), and
  the cat is now treating that promise as binding. Anyone owned by a
  cat recognises being held to terms they never meant to sign.
- Concrete details do the comedy work: the exact time (8:40, close
  enough to leaving time to hurt), the *warm* shoes (she has been
  there a while and is comfortable), and the unblinking stare that
  says negotiation is not on the table.
- Natural as an excuse to a boss, teacher, or friend: first person,
  conversational, no setup/punchline scaffolding.
- The punchline lands on the very last word — "contract" — which
  reframes a cat on a pair of shoes as legal enforcement, a fresher
  twist than the plain "my cat is my boss / hostage negotiation"
  cliche. Length is kept well inside the limit because length for
  its own sake is not scored.
"""

import os

EXCUSE = (
    "Sorry I'm late — last night I promised my cat we'd do nothing "
    "today, so at 8:40 she sat on my warm shoes, unblinking, to "
    "enforce the contract."
)


def main():
    """Write the single-line excuse to entry.txt in the output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
