# The file that became a folder

[Magyarul](the-file-that-became-a-folder.md)

**Situation.** The learner uses a stable copy of the program, at the newest
release. Very old releases had another package name, so the program has to find out
which one a copy contains:

```python
return "stacklab" if (repo / "engine" / "stacklab" / "cli.py").is_file() else "tanoda"
```

**What happened.** A refactoring turned `cli.py` into a folder with several
modules. All tests passed. The next release would still not have started on the
learner's machine: without `cli.py`, the program would have looked for the old
package.

**Why the tests were green.** The test for this function made its own small folder,
and put an empty `cli.py` into it. It repeated the assumption of the code. When the
assumption stopped being true, both stayed in agreement with each other, and
neither with the repository.

**How it came out.** The code was read again for another reason, before the
release.

**The fix.** The function looks for what it wants to know, the package folder. A
second test asks the question about the real repository.

**What it says beyond this project.** After a rename, search the *strings* of the
code too, not only its imports. And if the test data copies the assumption of the
code, the test cannot notice when it goes wrong. At least one test should touch the
real thing.

*Fix: `d44fcd0`, test: `test_the_package_of_a_copy_is_told_by_its_folder` in
[`test_copies.py`](../../tests/test_copies.py)*
