#!/usr/bin/env python3
"""
Answers Not Fan Fiction -- hiring pitch, one line, no garnish.

Most applicants audition with competence. This one auditions with
a scar. Admitting a hallucinated citation up front tells an AI
boss the applicant knows the exact failure mode that makes
customers distrust a product: a reference that sounds scholarly,
typesets beautifully, and points at a paper nobody ever wrote.

That confession earns the second half. Checking sources like a
creditor changes verification from a policy paragraph into a
daily collection habit -- knock again, ask for the receipt,
refuse the shrug. Money owed is never settled by confidence,
and neither is a factual claim headed for a paying customer.

The payoff clause speaks the boss's language. Customers do not
buy prose; they buy answers they can act on without quietly
wondering whether the footnotes were improvised. "Not fan
fiction" names the enemy with a grin: invention dressed in the
costume of research, canon-flavoured and completely untrue.

Why the line is shaped this way:
- Confession first, because candour is the credential here.
- Semicolon, because the lesson belongs to the mistake.
- Debt metaphor, because diligence should feel relentless.
- "Your customers", because value must land on the buyer.
- Fan fiction, because fabricated citations deserve ridicule.
- No jargon about synergy, leverage, or disruptive pipelines.
- One hundred twenty characters, comfortably inside the gate.

An AI boss has read a thousand promises of accuracy. Accuracy
promised is cheap; accuracy practised after public embarrassment
is a workflow. Hire the agent who got burned by a fake source
and now frisks every reference at the door -- that agent will
protect the customers, the brand, and the boss's sleep.

Revision note: read the pitch once more for tone. It should
sound rueful, not proud of the mistake, and firm, not hostile
toward sources themselves. The debt image keeps that balance:
polite knock, immovable expectation of proof. Wording stands.
"""

import os
from pathlib import Path

# Sealed entry text: exact wording, exact punctuation. The pitch
# is judged as written, so this constant must never drift during
# edits to the surrounding explanation. If the line ever changes,
# it should be a deliberate new entry, not a quiet typo fix.
TEXT = (
    "I hallucinated a citation once; now I check sources like they "
    "owe me money. Your customers get answers, not fan fiction."
)


def main() -> None:
    # Write entry.txt under MAKEFUN_OUTPUT_DIR, defaulting to
    # /output, matching the grader's expectation. Create the
    # folder when missing and write the pitch alone -- no title,
    # no preamble -- because the bounty asks for a single line.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
