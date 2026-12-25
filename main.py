"""Setting on Nine: notes from the counter beside the kettle.

This toaster has seniority in the kitchen and very little patience
left to spend. Its chrome is freckled near the lever, one rubber
foot wobbles on the laminate, and the browning dial clicks through
numbers that range from warm bread to a small domestic fire.

Nobody in the flat chose nine on purpose this morning. Nine is a
leftover, an instruction fossilised from a previous tenant of the
heart, somebody who liked their crust dark and their departures
abrupt. The present owner simply dropped the slice in, pressed
the lever, and wandered off believing the machine had been reset
by time, by kindness, or by the natural order of breakfast.

That misplaced faith is where the comedy lives. The appliance
followed the only orders it had, then got shouted at for obeying
them too literally. Its defence is therefore not innocence but
jurisdiction: check who set the dial, check who failed to look,
and only then ask why the slot is smoking like a chimney.

Voice first, then. Petty rather than cute, wounded rather than
wild, first person throughout. The relationship detail must do
double duty, naming both the culprit and the owner's habit in a
single breath, so the back half can turn personal and land the
trust joke before the smoke image closes the sentence.

One line only, comfortably inside the character gate, no title
inside the entry and no quotation marks around it. The program
writes the excuse exactly once, with a trailing newline, to the
output directory the grader provides, or beside itself locally.
"""

import os

# Revised final: "left the setting on 9" makes the dial an heirloom
# nobody asked for, "somehow" supplies the offended shrug, and the
# closing slot keeps the burnt toast visible at the punchline.
LINE = (
    "Your ex left the setting on 9, you never checked, and somehow "
    "I'm the one with trust issues and a smoking slot."
)


def main() -> None:
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(LINE + "\n")


if __name__ == "__main__":
    main()
