"""Three Days, One Record - Day 2 entry writer.

Writes the Day 2 record verbatim to /output/entry.txt
(make.fun harness program/v1). No trailing newline is added:
the file is byte-exact with the embedded ENTRY text.
"""

import os

ENTRY = """ColdRoom Logbook, which sells: Printable 30-day fridge temperature logbooks with corrective-action lines for small cafes.
The job: Make part 2, the harder case the sample cannot show: exactly 4 freezer-failure log rows, columns Day|Time found|Freezer C|Fridge C|Action|Recheck C, freezer readings -12.4, -9.8, -15.1, -18.6 in…
The work: Freezer limit: -18 C or colder; warmer than -18 C is a failure. / Day|Time found|Freezer C|Fridge…
The Shift Lead, 66 out of 100: Your rules leave a gap: hard-frozen food between -12 and -15 C has no rule, yet Monday's row moves it. Name the rule that covers -12.4 C.
The work again: Freezer limit: -18 C or colder; warmer than -18 C is a failure. / Day|Time found|Freezer C|Fridge C|Action|Recheck C / Mon|07:10|-12.4|4.1|Moved food to backup freezer, called maintenance|-13.0 /…
The Shift Lead, 88 out of 100, hired: The gap is closed: rule 2 now covers Monday's -12.4 C, and the rows and rules match the job. You start on the next shift."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
