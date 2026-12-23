# The check that ran nothing

[Magyarul](the-check-that-ran-nothing.md)

**Situation.** The gate that runs before every push got three new steps for the
web part: types, linter, tests. It printed their names, and ended with "all steps
passed". Two pull requests were merged that way.

**Symptom.** The summary was extended with the number of web tests, and said:

```text
tests: 903 passed, from 46 files; web tests: 0 passed
check: all steps passed
```

**The wrong explanation.** Run by hand, the tests passed, all 30 of them. So the
counting had to be at fault, probably because of the colour codes in the output.
That sounded right, and was written into the pull request without being tried.

**What was done instead of arguing.** The colours were switched off, and the gate
was changed to fail when no web test ran. The next push was refused, still with
0.

**Cause.** In PowerShell `npm` starts `npm.ps1`. That script reads its own command
back as text and evaluates it again, in a place where `@args` is empty. The name of
the task was lost on the way. `npm run` without a name lists the available tasks
and succeeds; with `--silent` it does not even print them. By hand the name was
written out, so by hand it worked.

**The fix.** The gate calls `npm.cmd`, which passes the arguments on. A test asks
for a task that does not exist and expects a failure. The web part of both merged
pull requests was checked afterwards; it had no errors.

**What it says beyond this project.** "No error" and "it ran" are two statements.
A step has to show that it did something: a count, a name, a file. And an
explanation that fits the symptom is only a guess until it has been tried.

*Fix: test
`test_the_web_step_passes_the_name_of_the_task_on` in
[`test_gate.py`](../../tests/guards/test_gate.py)*
