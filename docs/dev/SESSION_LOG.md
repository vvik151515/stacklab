# Munkanapló

Rövid, dátumozott bejegyzések: mi történt, mi lett ellenőrizve, hol folytatódik.

## 2026-12-21 – 1. munkamenet: v0.1 indítása

- A felhasználó jóváhagyta a tervet, három kiegészítéssel:
  - a bootstrap-push és a `main`-tiltás ne akadályozza egymást;
  - az „igazolt” állapothoz AI-tól független bizonyíték kell;
  - a mérföldkő-kapuk csak a már elkészült funkciókat követeljék meg.
- **Klón:** a repót klónoztam (üres volt), és csak a repó-szintű konfigurációban beállítottam a noreply e-mailt. A globális git-konfiguráció változatlan; a futás előtti és utáni állapotot összevetettem.
- **Hitelesített láthatóság-ellenőrzés:**
  - HTTP 200;
  - `full_name` `vvik151515/python_training`;
  - `private: true`, `visibility: private`;
  - `id` 1506133823, rögzítve a `.tanoda/repo.json`-ban.
- **Képességpróba:**
  - branch protection és rulesets: 403, „Upgrade to GitHub Pro or make this repository public”;
  - Actions engedélyezve;
  - token-scope-ok: `gist`, `repo`, `workflow`.

  Ezek alapján készült az ADR 0005.
- **Elkészült:** `repo_check`, `privacy.scan`, a hookok, a `check.ps1`, a CI, a nyilvántartás (73 egység), a CLI, a dokumentáció, az ADR 0001–0006.
- **A nyilvántartás-validátor öt valódi ütemezési ellentmondást talált** (egy előfeltétel későbbre volt tervezve, mint a ráépülő fejezet). Javítva: a P11–P14 a v0.8-ba, az E5–E6 a v0.10-be került.
- **A privát zóna létrehozva a repón kívül:** `private/` (a helyi privacy-szabályokkal), `userdata/`, `config.local.toml`.
