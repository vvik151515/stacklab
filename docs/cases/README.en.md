# Cases

[Magyarul](README.md)

Eight problems from the development of StackLab, with their causes and what was
changed so that they do not come back. They were chosen because each one says
something that is true outside this project too.

| Case | About | Found by |
| --- | --- | --- |
| [A 404 is not proof](a-404-is-not-proof.en.md) | security: what counts as evidence | the maintainer, reading a plan |
| [The value from before the line](the-value-from-before-the-line.en.md) | a correct display that answers another question | the maintainer, learning with it |
| [The right verdict for the wrong reason](the-right-verdict-for-the-wrong-reason.en.md) | testing a test | a screenshot |
| [The code was right, the sentence was not](the-code-was-right-the-sentence-was-not.en.md) | what running the code cannot show | an outside review |
| [The check that ran nothing](the-check-that-ran-nothing.en.md) | a gate that is green because it is empty | a count that was 0 |
| [Reading a program is not writing one](reading-is-not-writing.en.md) | measuring the wrong thing | an outside review |
| [Two processes for every object](two-processes-for-every-object.en.md) | performance: measure first | a push that took minutes |
| [The file that became a folder](the-file-that-became-a-folder.en.md) | refactoring, and tests that repeat the assumption | reading the code again |

During development every problem of this kind gets a record: the symptom with its
exact output, the cause, the fix, and the check that would find it next time. The
rule for the last part is in the
[development guide](../engineering/development.md#hibából-őr) (in Hungarian).
