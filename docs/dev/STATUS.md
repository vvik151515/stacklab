# Fejlesztési állapot (központi átadó dokumentum)

> Új munkamenet: ezt olvasd először, utána a `CLAUDE.md`-t. Gyors összefoglaló: `uv run tanoda status`.
> Frissítve: 2026-12-21.

## Cél

A Tanoda helyi, moduláris, hitelesített oktatási keretrendszer (M01–M15).
- Teljes terv: [docs/concept/implementation-plan.md](../concept/implementation-plan.md).
- Első kiemelt cél a **v0.3, az első tanulási kiadás**: az U1, a P1 és a P2 interaktívan, a tankönyvtől a vizsgáig.

## Aktuális mérföldkő: v0.1 – Alapok (folyamatban)

| Elem | Állapot | Bizonyíték |
| --- | --- | --- |
| Lokális klón, repó-szintű noreply e-mail | kész | `git config --local user.email` |
| Hitelesített láthatóság-ellenőrzés, `repo-id` rögzítve | kész | 2026-12-21: HTTP 200, `private: true`, `visibility: private`, id 1506133823 |
| GitHub-csomag képességei (ADR 0005) | kész | branch protection és rulesets 403 (Pro kell); Actions engedélyezve |
| Koncepció, terv, ADR 0001–0006, WORKFLOW, CLAUDE.md | kész | `docs/` |
| privacy-scan (staged, tracked, history, commit message) | kész | `tests/guards/test_privacy_scan.py` |
| Git hookok (pre-commit, pre-push + bootstrap-kivétel) | kész, a valódi push-próba hátravan | `scripts/hooks/` |
| Helyi kapu `scripts/check.ps1` + CI | kész, az első CI-futás hátravan | `.github/workflows/ci.yml` |
| Tananyag-nyilvántartás (73 egység, 12 dimenzió) | kész | `content/registry.yaml`, `docs/curriculum/STATUS.md` |
| `tanoda status`, `tanoda registry` | kész | `tests/test_registry.py` |
| Tartalomformátum (irányelvek), AST, validátor | **hátravan** | – |
| Csomagbetöltő (publikus + privát) | részben: a `config.py` megvan, a fejezetbetöltő hátravan | – |
| Frontend-váz (Vite, npm-zárolás) | **hátravan**, a v0.2 elejére tolva | – |

**Utolsó tesztfuttatás:** `uv run pytest`. Az összes teszt zöld; a pontos szám a SESSION_LOG-ban.

## Nyitott problémák és döntések

- **A felhasználó dönt:** az első CI-futás előtt nézze meg a GitHub számlázási oldalát (fizetési mód, keret). Ld. ADR 0005.
- **A privát (U) csomag állapota a CI-ban:**
  - A CI nem látja a privát csomagot, ezért a generált `docs/curriculum/STATUS.md` eltérhet a helyi és a CI-futás között, amint az U1 helyben létezik.
  - **Terv (v0.2):** a privát csomag QA-állapotáról darabszám- és hash-kivonat kerül a repóba, a `compute` pedig ezt használja, ha a privát gyökér hiányzik.
- **`tanoda ci-usage`:** az ADR 0005 szerint a v0.2-ben készül.

## Következő lépés

1. v0.1 lezárása:
   - tartalomformátum + AST + validátor (`engine/tanoda/core/`);
   - fejezetbetöltő;
   - `no-stub` ellenőrzés;
   - az első feature-ág PR-ral és CI-vel.
2. Utána a v0.2: az M11 gerince és az U1 átvitele (a forrás a Word-fejezet 2. kiadásának Markdown-ja a privát zónában).
