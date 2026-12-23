# Two processes for every object

[Magyarul](two-processes-for-every-object.md)

**Symptom.** Before a push, a scanner reads every version of every file in the Git
history and looks for private data. As the repository grew, a push took minutes.

**First, measuring.** The obvious suspect was the list of regular expressions. The
measurement said otherwise: the rules needed almost no time. The scanner started
two `git cat-file` processes for each object, and starting a process is expensive
on Windows.

| | Entries | Time |
| --- | --- | --- |
| Two processes per object | 862 | 148.5 s |
| One `git cat-file --batch` for all | 862 | 0.6 s |

**The risk.** This is a security check. A faster version that misses something
would be worse than a slow one, and "0 findings" proves nothing: that is also what
a scanner reports if it reads nothing.

**The proof.** The old and the new version ran on the same history, and their
entries were compared one by one: the same 862, with the same contents. Only then
was the old one removed.

**What it says beyond this project.** Measure before optimising, and compare the
whole result after replacing a part whose failure would be silent.

*Code: [`scan.py`](../../engine/stacklab/privacy/scan.py), test:
`test_history_entries_are_exact` in
[`test_privacy_scan.py`](../../tests/guards/test_privacy_scan.py)*
