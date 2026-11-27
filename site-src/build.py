#!/usr/bin/env python3
"""Build the multilingual assembly guide for GitHub Pages.

Source: site-src/guide.uk.html (Ukrainian). Output: docs/index.html (English),
docs/uk.html, docs/pl.html. Run from the repo root:  python3 site-src/build.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site-src" / "guide.uk.html"
OUT = ROOT / "docs"
REPO = "https://github.com/SashaGo3/diy-air-purifier"

LANGS = [("en", "index.html", "EN"), ("uk", "uk.html", "UA"), ("pl", "pl.html", "PL")]

# Changes applied to the source before translation (all languages).
COMMON = {
    "Фільтр Xiaomi, вентилятор Arctic P14, регулятор Gelid. Рожеві деталі друкуються на A1 mini з PolyTerra PLA Spring.":
        "Фільтр від очищувача Xiaomi, вентилятор Arctic P14 140 мм, регулятор Gelid. Рожеві деталі друкуються з PLA на столі 180 × 180 мм.",
    "<b>cad/purifier-a1mini.3mf</b>":
        f'<a href="{REPO}/blob/main/cad/purifier-a1mini.3mf"><b>cad/purifier-a1mini.3mf</b></a>',
}

T = {
"Збірка очищувача": ("DIY air purifier: assembly", "Montaż oczyszczacza"),
"Готовий очищувач: лоток з 3 ніжками, фільтр, вентилятор на кришці, Gelid спереду": ("Finished purifier: tray with 3 feet, filter, fan on the lid, Gelid at the front", "Gotowy oczyszczacz: tacka z 3 nóżkami, filtr, wentylator na pokrywie, Gelid z przodu"),
"ніжка": ("foot", "nóżka"),
"Фільтр від очищувача Xiaomi, вентилятор Arctic P14 140 мм, регулятор Gelid. Рожеві деталі друкуються з PLA на столі 180 × 180 мм.": ("A filter for Xiaomi purifiers, an Arctic P14 140 mm fan and a Gelid speed controller. The pink parts are printed in PLA on a 180 × 180 mm bed.", "Filtr do oczyszczacza Xiaomi, wentylator Arctic P14 140 mm i regulator Gelid. Różowe części drukuje się z PLA na stole 180 × 180 mm."),
"друк": ("printed", "druk"),
"Модель з CAD: квадратний лоток, 3 ніжки з трикутників, Gelid спереду, контур фільтра": ("CAD model: square tray, 3 truss feet, Gelid at the front, filter outline", "Model CAD: kwadratowa tacka, 3 kratownicowe nóżki, Gelid z przodu, obrys filtra"),
"Низ у CAD: лоток, 3 ніжки, Gelid, контур фільтра.": ("Bottom in CAD: tray, 3 feet, Gelid, filter outline.", "Dół w CAD: tacka, 3 nóżki, Gelid, obrys filtra."),
"3D-модель": ("3D model", "Model 3D"),
"Рожеве: деталі з файлів для друку, у тих місцях, де вони стоять після збирання. Крути мишкою або пальцем.": ("Pink: the printed parts, where they sit after assembly. Drag with a mouse or finger to rotate.", "Różowe: drukowane części, tam gdzie są po złożeniu. Obracaj myszką lub palcem."),
"3D-модель: лоток, 3 ніжки, кришка, решітка": ("3D model: tray, 3 feet, lid, guard", "Model 3D: tacka, 3 nóżki, pokrywa, osłona"),
"Завантаження…": ("Loading…", "Ładowanie…"),
"Вигляд": ("View", "Widok"),
"Зібрано": ("Assembled", "Złożony"),
"Розібрано": ("Exploded", "Rozłożony"),
"Фільтр і вентилятор": ("Filter and fan", "Filtr i wentylator"),
"У коробці": ("What you need", "Co jest potrzebne"),
"лоток 120 мм": ("tray 120 mm", "tacka 120 mm"),
"ніжка-дзеркало": ("mirrored foot", "nóżka lustrzana"),
"кришка 160 мм": ("lid 160 mm", "pokrywa 160 mm"),
"решітка на вентилятор": ("fan guard", "osłona wentylatora"),
"фільтр Xiaomi": ("Xiaomi-type filter", "filtr typu Xiaomi"),
"Arctic P14 + 4 гвинти": ("Arctic P14 + 4 screws", "Arctic P14 + 4 śruby"),
"гніздо DC": ("DC jack", "gniazdo DC"),
"перемичка Dupont": ("Dupont jumper", "przewód Dupont"),
"блок 12 V": ("12 V adapter", "zasilacz 12 V"),
"ізолента": ("electrical tape", "taśma izolacyjna"),
"термоклей (гніздо DC, ніжки)": ("hot glue (DC jack, feet)", "klej na gorąco (gniazdo DC, nóżki)"),
"викрутки: хрестова + мала пласка": ("screwdrivers: Phillips + small flat", "śrubokręty: krzyżak + mały płaski"),
"повстяні ніжки під кінці ніжок (за бажанням)": ("felt pads under the feet (optional)", "podkładki filcowe pod nóżki (opcjonalnie)"),
"Де стоять ніжки": ("Where the feet go", "Gdzie są nóżki"),
"Вигляд зверху, точно в масштабі. ": ("Top view, to scale. ", "Widok z góry, w skali. "),
"Перед": ("Front", "Przód"),
" (Gelid) унизу. Ніжки тільки там, де показано: бортик кожної вигнутий саме під це місце і стає по колу фільтра з запасом 1 мм.": (" (Gelid) is at the bottom. Put the feet only where shown: each lip is curved for exactly that spot and follows the filter circle with 1 mm to spare.", " (Gelid) jest na dole. Nóżki tylko tam, gdzie pokazano: rant każdej jest wygięty dokładnie pod to miejsce i pasuje do obwodu filtra z zapasem 1 mm."),
"униз": ("down", "w dół"),
"Вигляд зверху в масштабі: лоток, фільтр, Gelid спереду, 3 ніжки": ("Top view to scale: tray, filter, Gelid at the front, 3 feet", "Widok z góry w skali: tacka, filtr, Gelid z przodu, 3 nóżki"),
"ПЕРЕД · GELID": ("FRONT · GELID", "PRZÓD · GELID"),
"ЗАД · ГНІЗДО DC": ("BACK · DC JACK", "TYŁ · GNIAZDO DC"),
"Gelid, гніздо DC": ("Gelid, DC jack", "Gelid, gniazdo DC"),
"фільтр Ø 200": ("filter Ø 200", "filtr Ø 200"),
"опора: поки центр ваги над нею, не впаде": ("support area: it will not tip while the centre of mass is above it", "podparcie: dopóki środek ciężkości jest nad nim, nie przewróci się"),
" праворуч, ": (" on the right, ", " po prawej, "),
" ліворуч, обидві за ": (" on the left, both ", " po lewej, obie "),
"15 мм": ("15 mm", "15 mm"),
" від переднього краю. Третя ": (" from the front edge. The third ", " od przedniej krawędzi. Trzecia "),
" ззаду, за ": (" at the back, ", " z tyłu, "),
"45 мм": ("45 mm", "45 mm"),
" від центру стінки (на плані ліворуч від гнізда DC). Гніздо DC і обидва прорізи вільні.": (" from the centre of the wall (left of the DC jack on the plan). The DC jack and both slots stay clear.", " od środka ścianki (na planie na lewo od gniazda DC). Gniazdo DC i oba wycięcia są wolne."),
"Спереду ніжок немає: там Gelid і кабелі. Не став ніжку над гніздом DC чи прорізом.": ("No feet at the front: the Gelid and cables are there. Never put a foot over the DC jack or a slot.", "Z przodu nie ma nóżek: tam są Gelid i kable. Nie stawiaj nóżki nad gniazdem DC ani wycięciem."),
"На скільки можна нахилити": ("How far it can tilt", "Jak bardzo można przechylić"),
"Кут, після якого очищувач перекинеться. Центр ваги взято ≈ 185 мм над підлогою (оцінка, не вимір).": ("The angle at which the purifier tips over. Centre of mass taken as ≈ 185 mm above the floor (an estimate, not measured).", "Kąt, po którym oczyszczacz się przewróci. Środek ciężkości przyjęto ≈ 185 mm nad podłogą (szacunek, nie pomiar)."),
"вперед (на Gelid)": ("forward (towards the Gelid)", "do przodu (na Gelid)"),
"вперед-вбік": ("forward-sideways", "do przodu w bok"),
"назад-праворуч": ("back-right", "do tyłu w prawo"),
"назад-ліворуч": ("back-left", "do tyłu w lewo"),
"вбік і назад": ("sideways and back", "w bok i do tyłu"),
"Найслабший бік передній: там опора тільки Gelid. Став очищувач передом до стіни або туди, де його ніхто не зачепить.": ("The front is the weakest side: only the Gelid supports it there. Put the purifier with its front to a wall, or where nobody will knock it.", "Najsłabszy jest przód: tam podpiera tylko Gelid. Postaw oczyszczacz przodem do ściany albo tam, gdzie nikt go nie zahaczy."),
"Збирання": ("Assembly", "Montaż"),
"Чотири пластини друку: лоток, 3 ніжки, кришка, решітка": ("Four print plates: tray, 3 feet, lid, guard", "Cztery płyty druku: tacka, 3 nóżki, pokrywa, osłona"),
"Відкрий ": ("Open ", "Otwórz "),
", друкуй усі 4 пластини (4 = решітка на вентилятор). Без підтримок. ≈ 100 г PLA.": (" (Bambu Studio) and print all 4 plates (4 = fan guard), or slice the STL files yourself. No supports. ≈ 100 g PLA.", " (Bambu Studio) i wydrukuj wszystkie 4 płyty (4 = osłona wentylatora) albo potnij pliki STL sam. Bez podpór. ≈ 100 g PLA."),
"Гніздо DC зсередини в отвір задньої стінки, крапля термоклею": ("DC jack from the inside into the back-wall hole, a drop of hot glue", "Gniazdo DC od środka w otwór tylnej ścianki, kropla kleju"),
"зсередини": ("from the inside", "od środka"),
"середини": ("middle", "środka"),
"Ззаду: гніздо DC ": ("Back: push the DC jack ", "Z tyłu: gniazdo DC "),
" в отвір, носиком назовні. Крапля термоклею.": (" into the hole, nose facing out. A drop of hot glue.", " w otwór, końcówką na zewnątrz. Kropla kleju na gorąco."),
"зовні": ("outside", "na zewnątrz"),
"Вхід Gelid: червоний до плюса, сірий до мінуса, жовтий не підключати": ("Gelid input: red to plus, grey to minus, yellow not connected", "Wejście Gelid: czerwony do plusa, szary do minusa, żółtego nie podłączać"),
"вхід Gelid": ("Gelid input", "wejście Gelid"),
"гвинт до упору, потягни": ("tighten the screw, tug to check", "dokręć śrubę, pociągnij"),
"Блок ": ("Adapter ", "Zasilacz "),
"не в розетці": ("unplugged", "wyjęty z gniazdka"),
". Сірий → ": (". Grey → ", ". Szary → "),
", червоний → ": (", red → ", ", czerwony → "),
", жовтий нікуди. Затягни, потягни кожен дріт, обмотай ізолентою.": (", yellow nowhere. Tighten, tug each wire, wrap with electrical tape.", ", żółty nigdzie. Dokręć, pociągnij każdy przewód, owiń taśmą izolacyjną."),
"Gelid липкою стороною на передню стінку зовні, крутилкою назовні, між двома прорізами": ("Gelid, sticky side to the outside of the front wall, knob facing out, between the two slots", "Gelid stroną klejącą na przednią ściankę od zewnątrz, pokrętłem na zewnątrz, między dwoma wycięciami"),
"10 с": ("10 s", "10 s"),
"Спереду, ": ("Front, ", "Z przodu, "),
": зніми плівку зі скотчу Gelid, притисни до стінки на 10 с, крутилкою назовні, рівно між двома прорізами. Вхідний кабель у проріз, усередину.": (": peel the film off the Gelid tape and press it to the wall for 10 s, knob facing out, centred between the two slots. Feed the input cable through a slot to the inside.", ": zdejmij folię z taśmy Gelida, dociśnij do ścianki przez 10 s, pokrętłem na zewnątrz, równo między dwoma wycięciami. Kabel wejściowy przez wycięcie do środka."),
"Ніжка надіта на стінку лотка, між стійкою ніжки і стінкою 2 мм клею": ("Foot slid onto the tray wall, 2 mm of glue between the foot post and the wall", "Nóżka nasunięta na ściankę tacki, między słupkiem nóżki a ścianką 2 mm kleju"),
"стінка лотка": ("tray wall", "ścianka tacki"),
"2 мм клей": ("2 mm glue", "2 mm kleju"),
"бортик по колу фільтра": ("lip follows the filter circle", "rant po obwodzie filtra"),
"Довший кінець плеча ніжки дивиться до ": ("The longer end of each foot arm points to the ", "Dłuższy koniec ramienia nóżki skierowany jest do "),
" стінки. Тоді бортик точно стає по колу. Праворуч підійде тільки ": (" of the wall. Then the lip follows the circle exactly. On the right side use only ", " ścianki. Wtedy rant dokładnie trafia w obwód. Po prawej pasuje tylko "),
"Не на передню стінку і не над гніздом DC. Не перевертай ніжку дзеркально.": ("Not on the front wall and not over the DC jack. Do not flip a foot to its mirror image.", "Nie na przednią ściankę i nie nad gniazdem DC. Nie odwracaj nóżki lustrzanie."),
"Надінь 3 ніжки на край лотка там, де на плані вгорі. Постав фільтр на пробу: має сісти легко, з невеликим зазором. Тоді зніми фільтр і залий клеєм щілину 2 мм під кожною ніжкою. Дай висохнути.": ("Slide the 3 feet onto the tray rim where the plan above shows. Test-fit the filter: it should sit easily, with a small gap. Then lift the filter off and fill the 2 mm gap under each foot with glue. Let it set.", "Nasuń 3 nóżki na brzeg tacki tam, gdzie na planie wyżej. Przymierz filtr: ma wejść lekko, z małym luzem. Potem zdejmij filtr i wypełnij klejem szczelinę 2 mm pod każdą nóżką. Poczekaj, aż zastygnie."),
"Вентилятор наклейкою вниз на кришку, 4 гвинти знизу вгору, потік угору": ("Fan label side down on the lid, 4 screws from below, airflow up", "Wentylator naklejką w dół na pokrywę, 4 śruby od dołu, przepływ w górę"),
"Кришка кільцем ": ("Lid with the ring facing ", "Pokrywa pierścieniem "),
". Вентилятор наклейкою ": (". Fan with the label facing ", ". Wentylator naklejką "),
", тоді він дує вгору. 4 гвинти знизу вгору, легко: кришка 1,6 мм. Зверху на вентилятор натисни ": (", so it blows upward. Drive the 4 screws up from below, gently: the lid is 1.6 mm thick. On top of the fan, press on the ", ", wtedy dmucha w górę. 4 śruby od dołu do góry, delikatnie: pokrywa ma 1,6 mm. Na wentylator od góry wciśnij "),
"решітку": ("guard", "osłonę"),
": 4 штирки входять у вільні верхні отвори в кутах.": (": its 4 pins go into the free top corner holes.", ": 4 bolce wchodzą w wolne górne otwory w rogach."),
"Фільтр на ніжки, кришку з вентилятором зверху, кабель вентилятора зовні вниз до Gelid": ("Filter on the feet, lid with fan on top, fan cable down the outside to the Gelid", "Filtr na nóżki, pokrywa z wentylatorem na górę, kabel wentylatora po zewnątrz w dół do Gelida"),
"Фільтр на ніжки. Кришку з вентилятором зверху: кільце заходить в отвір. Кабель вентилятора ": ("Filter on the feet. Lid with fan on top: the ring goes into the opening. Run the fan cable ", "Filtr na nóżki. Pokrywę z wentylatorem na górę: pierścień wchodzi w otwór. Kabel wentylatora "),
" по фільтру вниз, у вихід Gelid.": (" down the filter into the Gelid output.", " po filtrze w dół, do wyjścia Gelida."),
"Штекер у гніздо, блок у розетку, крутилка на максимум, аркуш притягується до фільтра": ("Plug into the jack, adapter into the wall, knob to maximum, a sheet of paper is pulled to the filter", "Wtyk do gniazda, zasilacz do gniazdka, pokrętło na maksimum, kartka przyciągana do filtra"),
"максимум": ("maximum", "maksimum"),
"Штекер у гніздо, блок у розетку. Крутилку Gelid один раз на ": ("Plug into the jack, adapter into the wall. Turn the Gelid knob to ", "Wtyk do gniazda, zasilacz do gniazdka. Pokrętło Gelida raz na "),
" і так і лишай: шуму мало, а чистить найкраще. Піднеси аркуш до боку фільтра: має притягуватися.": (" once and leave it there: it is quiet and cleans best. Hold a sheet of paper to the side of the filter: it should be pulled in.", " i tak zostaw: hałasu mało, a czyści najlepiej. Przyłóż kartkę do boku filtra: powinna być przyciągana."),
"Ніколи": ("Never", "Nigdy"),
"Голі дроти плюс і мінус торкаються": ("Bare plus and minus wires touching", "Gołe przewody plus i minus się dotykają"),
"+ і − ніколи не торкаються.": ("+ and − never touch.", "+ i − nigdy się nie dotykają."),
"Не з'єднувати дроти, коли блок у розетці": ("Do not connect wires while the adapter is plugged in", "Nie łączyć przewodów, gdy zasilacz jest w gniazdku"),
"Нічого не з'єднуй, поки блок у розетці.": ("Connect nothing while the adapter is plugged in.", "Nic nie łącz, gdy zasilacz jest w gniazdku."),
"Фільтр міняй раз на 6–12 місяців: зніми кришку з вентилятором, підніми старий фільтр, постав новий. Ніжки й лоток лишаються.": ("Replace the filter every 6–12 months: lift off the lid with the fan, take out the old filter, put in a new one. The feet and tray stay.", "Filtr wymieniaj co 6–12 miesięcy: zdejmij pokrywę z wentylatorem, wyjmij stary filtr, włóż nowy. Nóżki i tacka zostają."),
"3D не завантажилось.": ("3D failed to load.", "Nie udało się załadować 3D."),
"Не вдалося завантажити деталь: ": ("Could not load part: ", "Nie udało się załadować części: "),
}

CYR = re.compile(r"[А-Яа-яІіЇїЄєҐґ]")
DELIM_L = r"(?<=[>\"'`])"
DELIM_R = r"(?=[<\"'`])"

NAV_CSS = """
.langs{display:flex;gap:6px;justify-content:flex-end;align-items:center;flex-wrap:wrap;max-width:880px;margin:0 auto 12px;font:600 .85rem Inter,system-ui,sans-serif}
.langs a{color:var(--ink);text-decoration:none;padding:4px 10px;border:1.5px solid var(--ink);border-radius:999px}
.langs a[aria-current="page"]{background:var(--ink);color:var(--paper)}
.langs a:hover,.langs a:focus-visible{text-decoration:underline}
.langs .gh{border:none;text-decoration:underline}
"""


def nav(cur):
    links = "".join(
        f'<a href="{f}" lang="{c}"{" aria-current=\"page\"" if c == cur else ""}>{label}</a>'
        for c, f, label in LANGS
    )
    return f'<nav class="langs" aria-label="Language">{links}<a class="gh" href="{REPO}">GitHub</a></nav>\n'


def build(lang, idx):
    s = SRC.read_text(encoding="utf-8")
    for a, b in COMMON.items():
        if a not in s:
            sys.exit(f"common string not found: {a[:60]}")
        s = s.replace(a, b)
    s = s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
    if lang != "uk":
        keys = sorted(T, key=len, reverse=True)
        for k in keys:
            v = T[k][idx]
            if "'" in k:
                s = s.replace(k, v)
            else:
                s = re.sub(DELIM_L + re.escape(k) + DELIM_R, lambda m: v, s)
        left = sorted(set(re.findall(r"[^<>\"'`]*[А-Яа-яІіЇїЄєҐґ][^<>\"'`]*", s)))
        if left:
            sys.exit(f"[{lang}] untranslated: {left}")
    head = (
        f'<!doctype html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    )
    s = head + s
    s = s.replace("</style>", NAV_CSS + "</style>\n</head>\n<body>", 1)
    s = s.replace("<main>", nav(lang) + "<main>", 1)
    s += "\n</body>\n</html>\n"
    return s


def main():
    OUT.mkdir(exist_ok=True)
    for lang, fname, _ in LANGS:
        idx = {"en": 0, "pl": 1}.get(lang, -1)
        (OUT / fname).write_text(build(lang, idx), encoding="utf-8")
        print("wrote", OUT / fname)
    (OUT / ".nojekyll").write_text("")


if __name__ == "__main__":
    main()
