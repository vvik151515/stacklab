# A 404 is not proof

[Magyarul](a-404-is-not-proof.md)

**Situation.** The repository started as a private one, and a push was not to go out
if it had become public by accident. So a check runs before every push.

**The first plan.** Ask GitHub for the repository without signing in. If the
answer is 404, strangers cannot see it, so it is private.

**What is wrong with it.** The maintainer noticed it when reading the plan, before
any code existed. A 404 has other causes too: the name was mistyped, the
repository was deleted or renamed, the request went to the wrong account. In each
of these cases the check would have said "private" about something it had never
seen.

**The decision.** The check asks with the owner's own credentials, and lets the
push through only on positive proof: status 200, the expected name and owner,
`private: true`, `visibility: "private"`, and the repository's recorded id. The id
matters because a deleted repository can be created again under the same name.
Every other answer blocks the push, and so does no answer.

**What it says beyond this project.** The absence of something is weak evidence.
A guard has to be built so that uncertainty stops it (fail closed). The other way
round, it works in every case except the one it was made for.

**Since then.** The repository is public, by the owner's decision
([decision](../adr/0042-public-repository.md), in Hungarian). The guard works the same
way; the expected visibility is now recorded by the owner, and a push stops if GitHub
says anything else.

*Code: [`repo_check.py`](../../engine/stacklab/gh/repo_check.py), tests:
[`test_repo_check.py`](../../tests/guards/test_repo_check.py)*
