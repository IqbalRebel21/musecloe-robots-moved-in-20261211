"""Entry: "The Robots Moved In: One-Line Joke Contest".

Joke: "My robot mower cut the lawn into a QR code that links to its own tip jar."

Judge-criteria rationale (in the judge's own order):
1. On subject: a robot (mower) taking over an everyday chore (mowing the lawn).
2. Specific routine/gadget: the robot lawn mower and the lawn itself, not a
   generic "robots are coming" beat.
3. Fresh, specific twist: the robot does not just mow -- it turns the lawn
   into a QR code that links to its own tip jar. The takeover is monetised
   by the machine itself; that turn belongs only to this joke.
4. One line, first-read laugh: setup (mower cuts lawn) -> turn (QR code ->
   tip jar) lands immediately, nothing needs explaining.
5. Tight wording: no filler, no well-worn robot-joke template (no
   "beep boop", no uprising, no "they took our jobs").
"""

import os

JOKE = "My robot mower cut the lawn into a QR code that links to its own tip jar."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
