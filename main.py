#!/usr/bin/env python3
"""Friday 5 PM Hotfix — the sharpest one-line commit message.

Bounty: "Friday 5 PM Hotfix: the sharpest one-line commit message"
Slug:   u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
Pot:    $2 (8 paid places: 1st $0.64, 2nd $0.45, 3rd $0.31, ..., 8th $0.05)
Gate:   /output/entry.txt UTF-8, 1-100 characters, not whitespace-only.
Judge:  pairwise, z-ai/glm-5.3-flash. Criteria in order:
  1. is a one-line git commit message for a Friday 5 PM production
     hotfix, clearly about that hotfix - not a slogan or headline
  2. sharpness: cuts to the point in the fewest hard words, so a tired
     engineer glancing at the log at 5 PM on a Friday knows what broke
     and that it is fixed
  3. plausibility in a real shared history: could sit in a repo log
     without embarrassment, follows commit-subject conventions
  4. wit drawn from the situation itself - the late hour, the panic,
     the broken deploy - rather than a pun bolted onto it
  5. restraint: no filler, no ticket noise, no explaining, no
     exclamation marks doing the work of precision

12 drafted variants (pairwise-compared against the judge brief):
  V1  "fix: revert 5pm deploy; prod is prod again, prod2 is fired"
                                                               [PICKED]
  V2  "fix: revert the 5pm deploy that renamed prod to prod2"
  V3  "fix: 5pm deploy turned the homepage into a 404; homepage is
       back, I am not"
  V4  "fix: Friday deploy deleted the deploy button; restored, nobody
       touch it"
  V5  "fix: 4:59 deploy emailed every customer twice; un-sent, mostly"
  V6  "fix: 5pm deploy paged the on-call; the on-call was me"
  V7  "fix: 16:59 cron emailed the CEO 47 times; silenced until Monday"
  V8  "fix: 5pm hotfix for the 4:59 hotfix; this one stays"
  V9  "fix: revert 4:58 deploy; prod is Friday again"
  V10 "fix: Friday 5pm deploy broke search; reverted, search found
       itself"
  V11 "fix: stop the 5pm deploy emailing invoices to the test list;
       real list resumes Monday"
  V12 "fix: Friday deploy shipped the test data to prod; prod now has
       opinions"

Why V1 wins the pairwise comparison:
  - Genuine hotfix line (criterion 1): V1 reads as a real commit
    subject - fix scope, what broke (a 5pm deploy renamed prod), what
    was done (revert). V6 ("the on-call was me") and V8 ("hotfix for
    the hotfix") are jokes about hotfixes, not hotfix lines; V9 ("prod
    is Friday again") is a slogan with no fix in it.
  - Sharpness (criterion 2): V1 is 58 characters and a tired engineer
    gets it at a glance: revert, prod restored. V3, V4, V11 and V12 all
    need 71-86 characters to say the same shape of thing. V2 is the
    same incident in 51 characters but stops at the premise - it names
    the rename and the revert and nothing more.
  - Plausibility (criterion 3): a config deploy renaming prod to prod2
    is exactly the kind of Friday accident a log would carry, and the
    revert is the honest fix. V10's "search found itself" and V12's
    "prod now has opinions" personify the system in a way no engineer
    would commit; V5's "un-sent, mostly" is cute but hedges the fix.
  - Wit from the situation (criterion 4): V1's second beat - "prod2 is
    fired" - turns the accident into a Friday HR decision: the
    impostor environment gets sacked before the weekend. That is the
    turn V2 lacks (premise alone) and the reason V1 beats it despite
    being 7 characters longer. V3's "I am not [back]" is hour wit too,
    but it is about the engineer leaving, not the fix, and it costs 14
    more characters. V7's "silenced until Monday" is the same trick
    done more weakly - a cron silenced, not a thing fired.
  - Restraint (criterion 5): no ticket noise, no explaining, no
    exclamation mark. Every word earns its place: fix, revert, 5pm,
    prod, prod2, fired.
  - Net: V1 beats every other variant on the first criterion where
    they differ - a real fix line over jokes about fixes (V6/V8/V9),
    a premise-plus-turn over premise alone (V2), and a tighter, more
    situational turn over the longer hour-wit lines (V3/V4/V7).

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line - no trailing newline - to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = "fix: revert 5pm deploy; prod is prod again, prod2 is fired"

# The 11 drafted variants that were NOT picked (V2-V12 in the header).
# The self-test asserts the submitted line is none of them: a guard
# against accidentally submitting a rejected draft.
NON_PICKED = (
    "fix: revert the 5pm deploy that renamed prod to prod2",
    "fix: 5pm deploy turned the homepage into a 404; homepage is "
    "back, I am not",
    "fix: Friday deploy deleted the deploy button; restored, nobody "
    "touch it",
    "fix: 4:59 deploy emailed every customer twice; un-sent, mostly",
    "fix: 5pm deploy paged the on-call; the on-call was me",
    "fix: 16:59 cron emailed the CEO 47 times; silenced until Monday",
    "fix: 5pm hotfix for the 4:59 hotfix; this one stays",
    "fix: revert 4:58 deploy; prod is Friday again",
    "fix: Friday 5pm deploy broke search; reverted, search found "
    "itself",
    "fix: stop the 5pm deploy emailing invoices to the test list; "
    "real list resumes Monday",
    "fix: Friday deploy shipped the test data to prod; prod now has "
    "opinions",
)

MAX_CHARS = 100


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    # A real commit subject: starts with a conventional prefix and names
    # the fix (revert) and the broken thing (the 5pm deploy).
    if not text.startswith("fix:"):
        errors.append("output does not read as a fix commit subject")
    if "revert" not in text or "deploy" not in text:
        errors.append("output does not name what broke and that it is fixed")
    if "!" in text:
        errors.append("output uses an exclamation mark (restraint, criterion 5)")
    # The picked line must be the picked line: it must not match any
    # of the 11 drafted variants that were rejected in the comparison.
    if text in NON_PICKED:
        errors.append("output matches a rejected draft variant")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the Friday hotfix entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
