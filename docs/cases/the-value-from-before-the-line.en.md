# The value from before the line

[Magyarul](the-value-from-before-the-line.md)

**Symptom.** In the step-by-step view a line such as `x = x + 1` was highlighted, and
next to it stood the old value of `x`. For a beginner this looks as if the line
had done nothing. The new value appeared one step later, beside another line.

**Cause.** Python's `sys.settrace` reports a line *before* it runs. The recording
passed this on as it was. Every value was correct, and belonged to the moment
Python had reported.

**The tempting fix.** Change the caption to "before the line". That would have been
true, and no help: the learner asks what this line did.

**The fix.** The view of a line now shows the values from the moment after it, and
marks what changed. A line that calls one of the program's own functions gets two
views: one when it goes in, and one when it is back with the result.

**What it says beyond this project.** A tool's own order of events is seldom the
order the user thinks in. The maintainer found this by learning from the page. No
test had looked for it, because by its own definition the view was right.

*Code: [`trace.py`, `views`](../../engine/stacklab/lab/trace.py), decision:
[ADR 0032](../adr/0032-show-what-really-happens.md)*
