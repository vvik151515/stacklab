"""Hungarian explanations for the errors a beginner meets most often.

Each entry says what the error means, the usual causes and what to check.
The wording follows the exception descriptions of the Python documentation
(https://docs.python.org/3/library/exceptions.html).
"""

from __future__ import annotations

import re
from typing import Any

CATALOGUE: dict[str, dict[str, Any]] = {
    "SyntaxError": {
        "title": "Szintaktikai hiba",
        "meaning": "A Python nem tudja értelmezni a kódot, ezért egyetlen sora sem fut le.",
        "causes": [
            "hiányzó kettőspont az if, for, def sor végén",
            "le nem zárt zárójel vagy idézőjel",
            "elgépelt kulcsszó",
        ],
        "check": "Nézd meg a jelzett sort és az előtte lévőt: a hiba gyakran egy sorral korábban kezdődik.",
    },
    "IndentationError": {
        "title": "Behúzási hiba",
        "meaning": "A Python a behúzásból tudja, melyik sor melyik blokkhoz tartozik, és itt ez nem egyértelmű.",
        "causes": [
            "a blokk sorai eltérő mértékben vannak behúzva",
            "hiányzik a behúzott blokk egy kettőspont után",
            "keveredik a tabulátor és a szóköz",
        ],
        "check": "Egy blokkon belül minden sor ugyanannyi szóközzel kezdődjön (a szokás 4).",
    },
    "NameError": {
        "title": "Ismeretlen név",
        "meaning": "A kód olyan nevet használ, amelyhez ezen a ponton nincs érték kötve.",
        "causes": [
            "elgépelés vagy kis- és nagybetű eltérés (Print, Type)",
            "a változó csak később kap értéket",
            "a név egy függvényen belül született, és kívülről használod",
        ],
        "check": "Keresd meg, hol kap értéket a név, és hogy ez a hiba helye előtt történik-e.",
    },
    "TypeError": {
        "title": "Típushiba",
        "meaning": "A művelet nem végezhető el ilyen típusú értéken, vagy rossz számú argumentumot kapott.",
        "causes": [
            'szöveg és szám összeadása ("a" + 1)',
            "függvényhívás hiányzó vagy fölösleges argumentummal",
            "None értékkel számolás, mert egy függvény nem adott vissza semmit",
        ],
        "check": "Írasd ki a résztvevő értékek típusát a type() függvénnyel.",
    },
    "ValueError": {
        "title": "Érvénytelen érték",
        "meaning": "A típus jó, de maga az érték nem megfelelő a művelethez.",
        "causes": ['int("abc"): a szöveg nem számot ír le', "kicsomagolásnál nem egyezik az elemek száma"],
        "check": "Nézd meg, pontosan milyen értéket kap a művelet.",
    },
    "JSONDecodeError": {
        "title": "Érvénytelen JSON",
        "meaning": "A szöveg nem érvényes JSON; az üzenet megmondja, hányadik karakternél akadt el az értelmezés.",
        "causes": [
            'csonka szöveg: hiányzik a záró } vagy "',
            "egyszeres idézőjel a kulcs körül",
            "a JSON előtt vagy után más szöveg is áll",
        ],
        "check": "Írasd ki a szöveget a jelzett pozíció körül (text[pos-20:pos+20]).",
    },
    "KeyError": {
        "title": "Hiányzó kulcs",
        "meaning": "A szótárban nincs ilyen kulcs.",
        "causes": ["elgépelt kulcs", "a kulcs csak bizonyos esetekben létezik"],
        "check": "Használd a d.get(kulcs) formát, vagy ellenőrizd előbb: if kulcs in d.",
    },
    "IndexError": {
        "title": "Érvénytelen index",
        "meaning": "A lista vagy szöveg nem ilyen hosszú.",
        "causes": ["az indexelés 0-tól indul, az utolsó elem indexe len(x) - 1", "üres listán x[0]"],
        "check": "Írasd ki a len() értékét és az indexet.",
    },
    "AttributeError": {
        "title": "Nem létező attribútum",
        "meaning": "Az objektumnak nincs ilyen nevű attribútuma vagy metódusa.",
        "causes": ["elgépelt metódusnév", "más típusú érték, mint amire számítottál (gyakran None)"],
        "check": "Nézd meg a típust (type(x)) és az elérhető neveket (dir(x)).",
    },
    "ZeroDivisionError": {
        "title": "Osztás nullával",
        "meaning": "A nullával való osztás nincs értelmezve.",
        "causes": ["üres adathalmaz átlaga", "nullára csökkenő számláló"],
        "check": "Az osztás előtt kezeld külön a nulla esetet.",
    },
    "RecursionError": {
        "title": "Túl mély rekurzió",
        "meaning": "Egy függvény túl sokszor hívta önmagát, hiányzik vagy nem teljesül a megállási feltétel.",
        "causes": ["nincs alapeset", "az alapeset sosem teljesül"],
        "check": "Ellenőrizd, hogy minden hívás közelebb visz-e az alapesethez.",
    },
    "EOFError": {
        "title": "Nincs bemenet",
        "meaning": "Az input() bemenetet várt, de a futtatásnak nincs bemenete.",
        "causes": ["input() hívás a laborban, bemenet megadása nélkül"],
        "check": "Adj meg bemenetet a futtatás mezőjében, vagy írd az értéket közvetlenül a kódba.",
    },
    "FileNotFoundError": {
        "title": "Nincs ilyen fájl vagy mappa",
        "meaning": "A megadott néven semmi sincs ott, ahol a program keresi.",
        "causes": [
            "a név az aktuális mappából indul, nem a program mappájából",
            "elgépelt név vagy elrejtett kiterjesztés (lista.txt.txt)",
            "írásnál: a mappa nem létezik, a megnyitás nem hozza létre",
        ],
        "check": 'Nézd meg, mi van valójában a mappában: print(list(Path(".").iterdir())).',
    },
    "FileExistsError": {
        "title": "Már van ilyen fájl vagy mappa",
        "meaning": "A művelet csak akkor sikerül, ha a név még szabad.",
        "causes": ['"x" mód meglévő fájlnál', "mkdir() meglévő mappánál, exist_ok=True nélkül"],
        "check": "Döntsd el, mi legyen a régivel: maradjon, vagy felülírható.",
    },
    "PermissionError": {
        "title": "Nincs jogosultság",
        "meaning": "Az operációs rendszer nem engedi ezt a műveletet ezen a fájlon vagy mappán.",
        "causes": [
            "Windowson egy másik program tartja nyitva a fájlt",
            "mappát próbálsz fájlként megnyitni",
            "a felhasználónak nincs joga hozzá",
        ],
        "check": "Zárd be a fájlt a többi programban, és nézd meg, fájl-e, nem mappa.",
    },
    "UnicodeDecodeError": {
        "title": "Más kódolású fájl",
        "meaning": "A bájtok nem értelmezhetők azzal a kódolással, amellyel a fájlt megnyitottad.",
        "causes": ["régi, cp1250 kódolású szövegfájl", "nem szöveges fájl (kép, táblázat, tömörített fájl)"],
        "check": "Nézd meg az első bájtokat a read_bytes() hívással, és add meg a valódi kódolást.",
    },
    "Timeout": {
        "title": "Időtúllépés",
        "meaning": "A program nem ért véget a megengedett időn belül, ezért leállítottuk.",
        "causes": ["végtelen ciklus: a feltétel sosem lesz hamis", "nagyon nagy adatmennyiség"],
        "check": "Nézd meg, változik-e a ciklusváltozó minden körben.",
    },
}

EXC_LINE = re.compile(r"^(?:[\w.]+\.)?(\w+(?:Error|Exception|Exit|Interrupt))(?::|$)")


def explain_type(name: str) -> dict[str, Any] | None:
    entry = CATALOGUE.get(name)
    return {"type": name, **entry} if entry else None


def explain_stderr(stderr: str) -> dict[str, Any] | None:
    """Find the exception in a traceback and explain it."""
    for line in reversed(stderr.strip().splitlines()):
        m = EXC_LINE.match(line.strip())
        if m:
            found = explain_type(m.group(1))
            if found:
                found["line_text"] = line.strip()
            return found
    return None
