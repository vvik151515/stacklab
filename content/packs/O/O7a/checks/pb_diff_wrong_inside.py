DIFF = """--- a/etlap.py
+++ b/etlap.py
@@ -1,3 +1,4 @@
 print("Étlap")
-print("leves", 890)
+print("leves", 950)
+print("saláta", 1200)
 print("tea", 450)"""


def szamol(diff):
    sorok = [sor for sor in diff.split("\n") if not sor.startswith(("--- ", "+++ "))]
    be = sum(1 for sor in sorok if sor.startswith("+"))
    ki = sum(1 for sor in sorok if "-" in sor)
    return be, ki


print(szamol(DIFF))
