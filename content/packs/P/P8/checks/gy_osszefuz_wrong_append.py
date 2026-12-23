from pathlib import Path

with open("osszes.log", "a", encoding="utf-8") as ki:
    for ut in sorted(Path("naplok").glob("*.log")):
        with open(ut, encoding="utf-8") as be:
            for sor in be:
                print(ut.stem, sor.rstrip("\n"), file=ki)
