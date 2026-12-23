# Telepítés és adatok

## Ami kell hozzá

- **Windows 10 vagy 11.** Linuxon és macOS-en még senki nem próbálta ki.
- **[uv](https://docs.astral.sh/uv/).** Ez telepíti a Pythont és a csomagokat,
  a projekt saját mappájába.
- **Git és Node.js 24**, ha a repóból telepítesz. A Node.js csak a webes felület
  elkészítéséhez kell.

## Telepítés a repóból

```powershell
git clone https://github.com/vvik151515/stacklab.git
cd stacklab
.\StackLab.cmd
```

A `StackLab.cmd` dupla kattintással is indítható. Az első indításkor letölti a
csomagokat, és elkészíti a webes felületet; ehhez kell internet. Utána a
böngészőben megnyílik az alkalmazás, és a további indításokhoz már nem kell
kapcsolat.

A program a `http://127.0.0.1:8765/` címen fut, csak ezen a gépen. A parancsablak
bezárásával vagy a `Ctrl+C` billentyűkkel áll le.

## Telepítés letöltött csomagból

A `stacklab package` parancs egyetlen zip fájlt készít a kiadáshoz, kész webes
felülettel. Aki ezt kapja meg, annak csak a uv kell: kicsomagolja, és elindítja a
`StackLab.cmd` fájlt. A v0.4.3-ig készült kiadásokhoz még nincs ilyen csomag.

## Hol vannak az adataid

A haladásod nem a program mappájába kerül, hanem mellé, a `userdata` mappába:

```
<mappa>/
├── stacklab/      a program
└── userdata/      profilok, mentések
```

Emiatt a program törölhető és újratelepíthető, a haladásod megmarad. Másik helyet
a program mappája melletti `config.local.toml` fájlban lehet megadni:

```toml
[paths]
userdata = "<a választott mappa teljes útja>"
```

Naponta egyszer mentés készül, és minden visszaállítás vagy újrakezdés előtt is.
Egy másik gépre a profiloldal „Profil letöltése” gombjával viheted át a profilodat
([parancsból is](commands.md#tanulói-profilok-és-mentések)).

## Frissítés

A repóból telepített példányban `git pull`, majd a szokásos indítás: ha a webes
felület régebbi a forrásánál, a program újra elkészíti.

Aki a StackLabot fejleszti is, annak érdemes külön, kiadott verzióról tanulnia.
A `stacklab stable update` egy stabil példányt készít a legújabb kiadásból, és
onnantól a `StackLab.cmd` azt indítja, új kiadáskor pedig frissíti
([részletek](commands.md#stabil-csatorna-és-gyakorlómásolatok)).

## Ha valami nem működik

| Amit látsz | Mit tegyél |
| --- | --- |
| `elobb az uv programot kell telepiteni` | telepítsd a uv-t, és nyiss új parancsablakot |
| `Node.js 24 kell hozzá` | telepítsd a Node.js-t, és indítsd el újra a programot |
| `már fut egy másik ablakban` | nincs teendő: a program megnyitja a futó példányt a böngészőben |
| `error: Failed to spawn: stacklab` | a `uv run stacklab` csak a program mappájából működik; máshonnan a `scripts\stacklab.ps1` indítja |
