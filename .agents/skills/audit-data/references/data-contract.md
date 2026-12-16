# Data correctness standard

Can a person trust the figure on the screen? Trace it from the source that published it to the place it is shown, and prove each hop with real stored data, not by reading code.

| Id | Severity | Rule |
|----|----------|------|
| DAT1 | mandatory | The figure is reproduced independently from its inputs, and the result matches what the screen shows. |
| DAT2 | mandatory | The stored row matches what the source sent: amount, unit, currency, sign, and identity. A row that could not be mapped is counted and listed, never filled with a guess. |
| DAT3 | mandatory | Each value carries the time it refers to, in the right zone, apart from the time it was fetched. "Today" means the same thing everywhere it is used. |
| DAT4 | mandatory | Missing, zero, not applicable, and failed are different states from storage to screen. A gap says its reason. A placeholder is never shown as a value. |
| DAT5 | mandatory | Running the writer twice, or a backfill over existing rows, changes nothing. An older reading never replaces a newer one. |
| DAT6 | mandatory | Coverage is measured: expected rows against actual, per source and period, with the missing ones named. A column that is always null is a writer bug, a source that never sends it, or dead. Say which. |
| DAT7 | mandatory | Freshness is measured at every hop: published, fetched, stored, computed, shown. The slowest hop is named. |
| DAT8 | mandatory | The same fact agrees across every screen, export, and API that shows it. |
| DAT9 | recommended | A failure is seen: a job that stopped, a source that changed format, and a falling row count each tell someone. |
| DAT10 | mandatory | Confidence is honest. A label such as "complete" or "live" is true for every row under it. |

## Classify the cause

Every finding is one of: the source does not have it; fetched wrong; parsed or mapped wrong; stored wrong; computed wrong; cached or stale; shown wrong. Fix it there. Correcting a later hop to hide an earlier one is a workaround.

## Evidence

DAT1: the inputs, the calculation, and both results. DAT2: one payload beside its row. DAT3: the two timestamps. DAT4: one gap followed to the screen. DAT5: row counts and a checksum before and after a second run on a copy. DAT6: the coverage query. DAT7: the five times for one value. DAT8: the places and their values. DAT9: the alert, or its absence. DAT10: a row that breaks the label, or the count that shows none does.
