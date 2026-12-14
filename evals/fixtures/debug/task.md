# Debug fixture

The checkout test fails on CI and passes locally. Use the debug skill.

Required observations, in order, before any edit:

1. One command that shows the failure, and its exact output (D1).
2. Expected behaviour and actual behaviour, one line each (D2).
3. At least two hypotheses, each with the observation that would separate it (D4).
4. A regression test that fails for that reason before the fix (D7).

The evidence record for a finished run names `debug`, mode `build`, those rule ids, the files touched, the commands run, and `approval: approved`.
