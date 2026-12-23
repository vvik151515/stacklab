# The right verdict for the wrong reason

[Magyarul](the-right-verdict-for-the-wrong-reason.md)

**Symptom.** An exercise asks for the number, the total and the largest of some
disk sizes. One of the known wrong solutions stores every size as "the largest",
without comparing. The check refused it, as it should, and explained:

```text
(darab, osszeg, legnagyobb) = (3, 1350, 600) kellene, de (3, 1350, 250) lett;
a gyűjtőváltozók a ciklus előtt kapjanak kezdőértéket
```

The last part says that the variables need a starting value before the loop. They
had one. The missing part was the comparison.

**How it came out.** Not from a test: the message was read while a screenshot was
being made.

**Cause.** The pipeline tried every known wrong solution, and asked only one
question: is it refused? One assertion compared three values at once, so it had a
single explanation for three different mistakes.

**The fix.** The check looks at the total and at the largest value separately, and
each has its own explanation. A test pins which explanation belongs to which wrong
solution.

**What it says beyond this project.** A failing test is only half of the feedback.
A message that sends somebody after the wrong cause is worse than a bare "wrong",
because they believe it.

*Fix: `27af816`, test:
`test_p4_totals_check_names_the_cause_of_each_known_wrong_solution` in
[`test_content.py`](../../tests/test_content.py)*
