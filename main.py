# SPDX-License-Identifier: MIT
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart-popup line to /output/entry.txt.

Shortlist considered (wit + worst-moment timing + painful realism):
- "Your PC will restart in 10 minutes to install an update you never asked
  for, fixing bugs you never had. 'Remind me later' is decorative. Your 40
  unsaved tabs have already said their goodbyes."
- "Restart required: I waited for your screen-share with your boss to
  install an update that moves one icon. Your 40 unsaved tabs? Gone.
  [Restart now] [Restart now, but politely]"
- "We're restarting to keep you secure. Not your unsaved document, not
  your 40 tabs, not your deadline in 9 minutes - just, abstractly, you."
- "Restart required. I watched you ignore me for 6 days, so I'm doing
  this during your screen-share, in front of your boss, like a
  professional."
- "Your computer will restart now to install updates. The 'Later' button
  is a social experiment. Your unsaved work is the control group."

Winner below: it stacks the cruelest timing (3 a.m. was available, the
client call was chosen), concrete losses (unsaved spreadsheet, 40 tabs),
a trivial payoff (one emoji), and fake-choice buttons as the last beat.
"""

# The emoji, tragically, is not even one anyone asked for.
import os

ENTRY = (
    "Restart required. I could've updated at 3 a.m. while you slept, "
    "but I picked your client call, your unsaved spreadsheet, and 40 "
    "tabs you'll never read \u2014 all to add one emoji. [Now] [Also now]"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
