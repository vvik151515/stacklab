# Code tour: what happens when you press Check

[Magyarul](code-tour.md)

This page follows one click through the program, from the browser to the stored
result. It touches every important part once. It is best read with the files
open.

The task is exercise `gy-port` of chapter 3: a program asks for a port number and
prints its category. RFC 6335 sets the limits: 0–1023 system port, 1024–49151
registered port, 49152–65535 dynamic port. The learner has written this, and
presses *Ellenőrzés* (Check):

```text
port_sz = input("Port: ").strip()
if not port_sz.isdecimal():
    kategoria = "érvénytelen"
elif int(port_sz) < 1023:
    kategoria = "rendszerport"
elif int(port_sz) < 49151:
    kategoria = "regisztrált port"
…
```

It works for 443, 8080 and 50000. It is still wrong: `<` stands where `<=` should,
so 1023 and 49151 fall into the next category.

## 1. The exercise is text

**[`parse.py`, `parse_chapter`](../../engine/stacklab/core/parse.py)**

The exercise is not in the program. It is a few lines in
[`content/packs/P/P3/chapter.md`](../../content/packs/P/P3/chapter.md):

```text
:::exercise id=gy-port objective="o2 o5" kind=program ladder=transfer check=gy_port
**Portszám besorolása.** Egy tűzfalszabály-ellenőrző a megadott portszámot …
:::
```

`parse_chapter` turns the whole file into a tree of nodes. The page draws that
tree, the Word export writes it, the search reads it. `objective=` says what the
exercise measures, `check=` names the file that will judge the solution.

**Why this way.** The course has to be readable and correctable without touching
the program, and a new course must not need new code
([ADR 0003](../adr/0003-content-as-data.en.md)). The price is a format of our own,
with a parser and a validator to maintain.

## 2. The page sends the code

**[`api.ts`, `call`](../../web/src/api.ts)**

Every request of the page goes through one function. It adds two headers: the
session token, and which learner the page works for.

The learner is not remembered on the server. Each page names its own, so two
browser tabs can serve two learners at once.

## 3. The guard at the door

**[`guard.py`, `refusal`](../../engine/stacklab/server/guard.py)**

This server runs any program it is given. That is its job, and it is also the
largest risk in the project: a web page opened in another tab could send it a
program too. Two questions stand before every request:

```python
    if request.headers.get("host") not in hosts:
        return "unexpected Host header"
```

- **Did the request come to this address?** An attacker can point their own domain
  name at `127.0.0.1` (DNS rebinding). The browser then reaches this server, but
  the `Host` header still holds the attacker's name.
- **Does it carry the token?** The server makes a new one at each start and writes
  it into the page it sends. Another site can send a request, but cannot read that
  page. The comparison is `secrets.compare_digest`, which takes the same time
  wherever the first difference is.

## 4. The route

**[`practice.py`, `check`](../../engine/stacklab/server/routes/practice.py)**

```python
@router.post("/api/check/{cid}/{exercise}")
def check(ctx: Ctx, me: Me, cid: str, exercise: str, body: CodeIn) -> dict[str, Any]:
```

The signature lists what the route works with. `Ctx` is the course, `Me` is the
database of the learner named in the header, `CodeIn` is the body, with a limit on
its length. FastAPI builds all three before the function starts, and refuses the
request if one of them cannot be built. They are defined in
[`context.py`, `Context`](../../engine/stacklab/server/context.py).

The function itself is short: find the check, run it, write down the result,
answer. Until v0.4.3 all 75 endpoints were inside one function of 700 lines. The
division by topic was checked by comparing the description of the API before and
after: it did not change by a character.

## 5. A process of its own

**[`sandbox.py`, `run_files`](../../engine/stacklab/lab/sandbox.py)** and
**[`checks.py`, `run_checks`](../../engine/stacklab/lab/checks.py)**

The learner's code never runs inside the server. An endless loop or a `sys.exit()`
would take the server with it. `run_files` makes an empty temporary folder, puts
the files into it, and starts a new Python:

```python
                [sys.executable, "-I", "-X", "utf8", entry, *args],
```

`-I` means isolated: the new process does not see the engine, the installed
packages of the user, or the current folder. It gets a time limit, and when the
time is over it is stopped.

Four files go into the folder: the learner's `solution.py`, the exercise's
[`checks.py`](../../content/packs/P/P3/checks/gy_port.py), a small program that
runs the one against the other, and the data files, if the exercise has any. The
check tries the limits of every range, and the text it raises is what the learner
reads:

```text
✓ 443: rendszerport
✗ a tartományhatárok: 0, 1023, 1024, 49151, 49152, 65535, 65536
    a 1023 portra 'rendszerport' kellene, de 'regisztrált port' lett
✓ nem szám (https, -1, üres): érvénytelen, és nincs hibaüzenet
```

It names the input and the difference. It does not say "use `<=`".

**What it does not protect from.** The code runs with the learner's rights, so it
could delete their files. That is acceptable while people run their own code on
their own machine. A shared server would need a container for each run.

## 6. What the result is worth

**[`store.py`, `add_event`](../../engine/stacklab/storage/store.py)** and
**[`assess.py`, `bkt`](../../engine/stacklab/learning/assess.py)**

The route adds one row to the learner's `events` table: which exercise, passed or
not, which checks failed. Nothing else is stored about the knowledge itself.

The estimate is computed from the events when a page asks for it. The method is
Bayesian Knowledge Tracing: a probability that the learner has the skill, which
every answer moves.

```python
        if correct:
            post = p * (1 - P_SLIP) / (p * (1 - P_SLIP) + (1 - p) * guess)
```

It starts at 0.2. After one right program it is 0.845, just below the 0.85 that
counts as mastered. After a right answer to a question with four options it is
only 0.553, because one in four guesses is right.

**Why not a language model.** The number has to be explainable to the person it is
about, has to come out the same tomorrow, and has to work without the internet
([ADR 0011](../adr/0011-adaptive-learning.en.md)).

**What it cannot tell.** The parameters come from the literature, not from
measurements of this course. So the estimate alone never makes an objective
mastered: a problem that no chapter has shown must also have been solved.

## 7. Who checks the check?

**[`mutants.py`, `variants`](../../engine/stacklab/qa/mutants.py)**

A check that accepts everything also reports "passed". Before a chapter counts as
verified, its reference solutions are broken on purpose, one place at a time, and
the check has to notice. For this exercise:

| The change | Noticed |
| --- | --- |
| `not port_sz.isdecimal()` → `port_sz.isdecimal()` | yes |
| `int(port_sz) <= 1023` → `int(port_sz) < 1023` | yes |
| `int(port_sz) <= 49151` → `int(port_sz) < 49151` | yes |
| `int(port_sz) <= 65535` → `int(port_sz) < 65535` | yes |
| `kategoria` → `-kategoria` | yes |
| `input("Port: ").strip()` → `input("Port: ")` | no |

The last one is allowed: the line is given in the exercise, which says nothing
about spaces. Such an exception has to be written down with its reason in
[`mutants.yaml`](../../content/packs/P/P3/checks/mutants.yaml), and the check
fails if an exception is no longer needed.

The second row is exactly the mistake the learner made above.

## If you want to see more

| Question | Where to look |
| --- | --- |
| How does the step-by-step view know what happened inside one line? | [`_tracer.py`, `Watcher`](../../engine/stacklab/lab/_tracer.py) puts a call around the parts of the line before it runs |
| How is it known that an example uses only what was taught? | [`constructs.py`, `used`](../../engine/stacklab/core/constructs.py) reads the syntax tree |
| Can every objective be reached after a failure too? | [`measurable.py`, `problems`](../../engine/stacklab/qa/measurable.py) sends two made-up learners through the chapter |
| What stops the parts from growing together? | [`test_architecture.py`, `MUST_NOT_USE`](../../tests/test_architecture.py) |
| What went wrong along the way? | [the cases](../cases/README.en.md) |
