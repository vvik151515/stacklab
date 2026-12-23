"""Hungarian explanations for the errors a beginner meets most often.

The reader shows them only on request: the learner reads the message first.
Where the message itself names the culprit, READINGS puts that very message
into words. Otherwise the entry of the error type says what it means, the
usual causes and what to check. The wording follows the exception descriptions of the Python documentation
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
    "UnboundLocalError": {
        "title": "Helyi név, még érték nélkül",
        "meaning": "A függvény egy olyan helyi nevet olvas, amely azon a ponton még nem kapott értéket.",
        "causes": [
            "ugyanaz a név a függvényen kívül is létezik, de belül is értéket kap",
            "az értéket adó sor egy olyan ágban van, amely most nem futott le",
        ],
        "check": "Keresd meg a függvényben az összes sort, ahol ez a név a = bal oldalán áll.",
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
    "RuntimeError": {
        "title": "Futás közbeni hiba",
        "meaning": "A program futás közben olyat tett, amit a Python nem enged. A pontos okot az üzenet szövege adja.",
        "causes": ["egy szótár mérete megváltozott, miközben egy ciklus végigment rajta"],
        "check": "Nézd meg, mit csinál a megjelölt sor körüli ciklus azzal, amin végigmegy.",
    },
    "ModuleNotFoundError": {
        "title": "Nincs ilyen modul",
        "meaning": "Az import sorában megadott modult a Python nem találta meg.",
        "causes": ["elgépelt modulnév", "a saját fájlod nem a program mellett van", "a csomag nincs telepítve"],
        "check": "Vesd össze a nevet betűről betűre a fájl vagy a csomag nevével (a .py nem része a névnek).",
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

KINDS = {
    "int": "egész szám",
    "float": "tört szám",
    "str": "szöveg",
    "bool": "logikai érték",
    "list": "lista",
    "tuple": "tuple",
    "dict": "szótár",
    "set": "halmaz",
    "bytes": "bájtsor",
    "NoneType": "a None, vagyis nincs érték",
    "function": "függvény",
    "builtin_function_or_method": "beépített függvény",
    "type": "típus",
}


def _kind(name: str) -> str:
    return f"{KINDS[name]} ({name})" if name in KINDS else f"{name} típusú érték"


# (error type, the message, what it says about this very program, what to look at next). A group in {braces} is put in
# as it stands, in {braces!k} as the name of a type.
READINGS: list[tuple[str, str, str, str]] = [
    (
        "NameError",
        r"name '(.+?)' is not defined\. Did you mean: '(.+?)'\?",
        "A Python ezt a nevet nem ismeri: {0}. Van viszont egy hasonló: {1}.",
        "Vesd össze a két nevet betűről betűre. A kis- és a nagybetű is számít.",
    ),
    (
        "NameError",
        r"name '(.+?)' is not defined",
        "A Python ezt a nevet nem ismeri: {0}.",
        "Kapott már értéket ez a név, mielőtt ide ért a program? Vagy szövegnek szántad, és kimaradt az idézőjel?",
    ),
    (
        "UnboundLocalError",
        r"cannot access local variable '(.+?)'",
        "A függvényen belül ennek a névnek itt még nincs értéke: {0}.",
        "Keresd meg a függvényben a sort, ahol értéket kap. Ha van ilyen, a név az egész függvényben helyi, "
        "és a kívül lévő, azonos nevű változót nem látja.",
    ),
    (
        "TypeError",
        r"unsupported operand type\(s\) for (.+?): '(.+?)' and '(.+?)'",
        "A művelet jele: {0}. A bal oldalán ez áll: {1!k}, a jobb oldalán ez: {2!k}. "
        "Ezzel a két típussal a művelet nem végezhető el.",
        "A kettő közül melyik típusa lep meg? Keresd meg a sort, ahol az az érték született.",
    ),
    (
        "TypeError",
        r"can only concatenate (\w+) \(not \"(.+?)\"\) to \w+",
        "A + bal oldalán ez áll: {0!k}, a jobb oldalán ez: {1!k}. Összefűzni csak két egyforma típust lehet.",
        "Számolni akartál vagy szöveget összerakni? Aszerint kell az egyik oldalt átalakítani.",
    ),
    (
        "TypeError",
        r"'(.+?)' not supported between instances of '(.+?)' and '(.+?)'",
        "Az összehasonlítás jele: {0}. A bal oldalán ez áll: {1!k}, a jobb oldalán ez: {2!k}. "
        "A kettő között nincs sorrend.",
        "Melyik oldal típusa nem az, amire számítottál? Keresd meg, hol született az az érték.",
    ),
    (
        "TypeError",
        r"'(.+?)' object is not iterable",
        "A program végig akart menni egy értéken, de az ez: {0!k}. Ezen nincs mit végigmenni.",
        "Mi áll a megjelölt sorban az in után vagy a zárójelben? Minek kellene ott lennie?",
    ),
    (
        "TypeError",
        r"'(.+?)' object is not callable",
        "Egy név vagy érték után kerek zárójel áll, ezért a Python meghívná, de az értéke ez: {0!k}.",
        "Kimaradt egy műveleti jel a zárójel elől? Vagy egy függvény nevét használtad korábban változónak?",
    ),
    (
        "TypeError",
        r"'(.+?)' object is not subscriptable",
        "Egy érték után szögletes zárójel áll, de az érték ez: {0!k}. Ennek nincsenek elemei.",
        "Írasd ki az értéket a megjelölt sor előtt. Az van benne, amire számítottál?",
    ),
    (
        "TypeError",
        r"'(.+?)' object does not support item assignment",
        "A program egy elemet át akart írni, de az érték ez: {0!k}. Az elemei nem írhatók át.",
        "Új értéket kell készítened a régiből, vagy eleve listára volna szükség?",
    ),
    (
        "TypeError",
        r"unhashable type: '(.+?)'",
        "Szótár kulcsa és halmaz eleme csak olyan érték lehet, amelyik nem változhat meg. Ez viszont: {0!k}.",
        "Mi az, ami egyértelműen azonosítja az adatot, és nem változik?",
    ),
    (
        "TypeError",
        r"(\w+)\(\) missing \d+ required positional arguments?: (.+)",
        "A {0}() hívásából kimaradt, ami ehhez a paraméterhez tartozik: {1}.",
        "Vesd össze a hívást a függvény def sorával: ugyanannyi érték áll a két zárójelben?",
    ),
    (
        "TypeError",
        r"(\w+)\(\) takes (\d+) positional arguments? but (\d+) (?:was|were) given",
        "A {0}() ennyi értéket vár: {1}. A hívás ennyit adott át: {2}.",
        "Vesd össze a hívást a függvény def sorával.",
    ),
    (
        "TypeError",
        r"object of type '(.+?)' has no len\(\)",
        "A len() ezt kapta: {0!k}. Ennek nincs hossza.",
        "Mit kellett volna kapnia? Írasd ki az értéket előtte.",
    ),
    (
        "ValueError",
        r"invalid literal for int\(\) with base 10: (.+)",
        "Az int() ezt a szöveget kapta: {0}. Ez nem egy egész szám leírása.",
        "Melyik jel van benne, ami nem számjegy? Üres is lehet. Honnan jött ez a szöveg?",
    ),
    (
        "ValueError",
        r"could not convert string to float: (.+)",
        "A float() ezt a szöveget kapta: {0}. Ez nem egy szám leírása.",
        "Melyik jel zavarja? A tizedesjel a Pythonban pont, nem vessző.",
    ),
    (
        "ValueError",
        r"not enough values to unpack \(expected (\d+), got (\d+)\)",
        "A bal oldalon ennyi név áll: {0}. A jobb oldalon csak ennyi érték van: {1}.",
        "Írasd ki a jobb oldalt a megjelölt sor előtt, és számold meg az elemeit.",
    ),
    (
        "ValueError",
        r"too many values to unpack \(expected (\d+)",
        "A bal oldalon ennyi név áll: {0}. A jobb oldalon ennél több érték van.",
        "Írasd ki a jobb oldalt a megjelölt sor előtt, és számold meg az elemeit.",
    ),
    (
        "KeyError",
        r"('.*'|\".*\"|-?[\d.]+)",
        "A szótárban nincs ilyen kulcs: {0}.",
        "Milyen kulcsok vannak benne valójában? Írasd ki a szótárt a megjelölt sor előtt.",
    ),
    (
        "IndexError",
        r"(?:list|string|tuple) index out of range",
        "A program olyan helyet kért, amely nincs. Három elemnél a helyek: 0, 1 és 2.",
        "Hány elem van benne, és hányas indexet kért a sor? Mindkettőt írasd ki előtte.",
    ),
    (
        "AttributeError",
        r"'(.+?)' object has no attribute '(.+?)'",
        "A pont előtt ez áll: {0!k}. Ennek nincs ilyen nevű művelete vagy adata: {1}.",
        "A nevet írtad el, vagy a pont előtti érték nem az, amire számítottál?",
    ),
    (
        "ModuleNotFoundError",
        r"No module named '(.+?)'",
        "A Python ezt a modult nem találta: {0}.",
        "Jól írtad a nevet? Ha a saját fájlod, ott van a program mellett?",
    ),
    (
        "RuntimeError",
        r"dictionary changed size during iteration",
        "Egy ciklus éppen végigment a szótáron, amikor abba új kulcs került, vagy kikerült belőle egy.",
        "Gyűjtsd ki előbb, mit kell változtatni, és a ciklus után változtass.",
    ),
    (
        "SyntaxError",
        r"'(.)' was never closed",
        "Ennek a nyitó jelnek nincs párja: {0}",
        "Számold meg a nyitó és a záró jeleket a megjelölt helytől kezdve.",
    ),
    (
        "SyntaxError",
        r"unterminated (?:triple-quoted )?(?:f-)?string literal",
        "Egy szöveg elkezdődött, de a záró idézőjele hiányzik.",
        "Ugyanazzal a jellel zártad, amellyel nyitottad?",
    ),
    (
        "SyntaxError",
        r"expected ':'",
        "Ide kettőspont kellene.",
        "Az if, elif, else, for, while és def sora kettősponttal végződik.",
    ),
    (
        "SyntaxError",
        r"Maybe you meant '==' or ':=' instead of '='\?",
        "Egyetlen = áll ott, ahol egy feltétel kellene. Az értéket ad, nem összehasonlít.",
        "Azt akartad megkérdezni, egyenlő-e a két oldal? Arra a == való.",
    ),
    (
        "SyntaxError",
        r"leading zeros in decimal integer literals",
        "Egy egész szám nullával kezdődik, ez a Pythonban nem írható le így.",
        "Mennyiség ez, vagy azonosító? Az azonosító szöveg, idézőjelek között.",
    ),
    (
        "IndentationError",
        r"expected an indented block after (.+?) on line (\d+)",
        "Beljebb kezdett sornak kellene jönnie ez után a sor után: {1}.",
        "Mely sorok tartoznak alá? Azokat kezdd négy szóközzel beljebb.",
    ),
    (
        "IndentationError",
        r"unexpected indent",
        "Ez a sor beljebb kezdődik, mint az előtte lévő, pedig nem nyílt új blokk.",
        "Van fölötte kettősponttal végződő sor, amelyhez tartozna?",
    ),
    (
        "IndentationError",
        r"unindent does not match any outer indentation level",
        "Ez a sor olyan mélyen kezdődik, ahol egyik fölötte lévő blokk sem.",
        "Számold meg a szóközöket a sor elején és a fölötte lévő sorokban.",
    ),
]

EXC_LINE = re.compile(r"^(?:[\w.]+\.)?(\w+(?:Error|Exception|Exit|Interrupt))(?::|$)")


def _read(name: str, message: str) -> dict[str, Any]:
    """This very message in words, if it is one of the common ones."""
    for kind, pattern, said, check in READINGS:
        m = re.search(pattern, message) if kind == name else None
        if m:
            for i, group in enumerate(m.groups()):
                said = said.replace(f"{{{i}}}", group).replace(f"{{{i}!k}}", _kind(group))
            return {"meaning": said, "causes": [], "check": check}
    return {}


def explain_type(name: str, message: str = "") -> dict[str, Any] | None:
    entry = CATALOGUE.get(name)
    return {"type": name, **entry, **_read(name, message)} if entry else None


def explain_stderr(stderr: str) -> dict[str, Any] | None:
    """Find the exception in a traceback and explain it."""
    for line in reversed(stderr.strip().splitlines()):
        m = EXC_LINE.match(line.strip())
        if m:
            found = explain_type(m.group(1), line.partition(":")[2].strip())
            if found:
                found["line_text"] = line.strip()
            return found
    return None
