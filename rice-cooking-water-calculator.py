# Day 68 - 2026-12-13 - Rice Cooking Water Calculator
# Repo: 2026-12-13-rice-cooking-water-calculator
# What it does: koy jon manush khabe ba koy cup chal ranna hobe, seta dile
# chal koto gram/cup lagbe ar pani koto cup/ml dite hobe hisab kore dey.
# Chal er dhoron onujayi panir ratio alada neya jay, ar nijer pochondo moto
# norom/shokto bhat chaile ratio nijeo diye deya jay.
# Useful for: bhat ranna korte giye pani kom-beshi hoye bhat norom ba
# shokto hoye jawa erate, ar mehman ashle chal er poriman thik rakhte.
#
# Usage:
#   python3 rice-cooking-water-calculator.py --people 4
#       -> 4 joner jonno chal ar panir hisab (sada chal)
#   python3 rice-cooking-water-calculator.py --cups 2 --type basmati
#       -> 2 cup basmati chal er jonno pani koto lagbe
#   python3 rice-cooking-water-calculator.py --cups 3 --ratio 1.8
#       -> nijer ratio (1 cup chal e 1.8 cup pani) diye hisab
#   python3 rice-cooking-water-calculator.py --test
#   python3 rice-cooking-water-calculator.py   (interactive)

import sys

# 1 cup chal er jonno koto cup pani - shurur hisab hishebe, ranna onujayi
# kom-beshi hote pare tai --ratio diye bodle neya jay.
WATER_RATIO = {
    "sada": 1.5,      # sadharon sada chal
    "basmati": 1.5,
    "brown": 2.0,
    "polao": 1.5,
    "biryani": 1.25,  # ordhek seddho kore pore dum e deya hoy bole kom
}

GRAMS_PER_CUP = 185        # 1 cup chal motamuti 185 gram
ML_PER_CUP = 240           # 1 cup pani = 240 ml
GRAMS_PER_PERSON = 75      # 1 joner jonno shukna chal motamuti 75 gram


def rice_for_people(people):
    """Koy joner jonno koto gram ar cup chal lagbe."""
    if people <= 0:
        raise ValueError("manush er songkhya 0 er beshi hote hobe")
    grams = people * GRAMS_PER_PERSON
    return grams, grams / GRAMS_PER_CUP


def water_for_rice(cups, rice_type="sada", ratio=None):
    """Chal er cup onujayi pani koto cup ar ml lagbe."""
    if cups <= 0:
        raise ValueError("chal er poriman 0 er beshi hote hobe")
    if ratio is None:
        if rice_type not in WATER_RATIO:
            raise ValueError("chal er dhoron hobe: " + ", ".join(WATER_RATIO))
        ratio = WATER_RATIO[rice_type]
    if ratio <= 0:
        raise ValueError("ratio 0 er beshi hote hobe")
    water_cups = cups * ratio
    return water_cups, water_cups * ML_PER_CUP, ratio


def show(cups, rice_type="sada", ratio=None, people=None):
    water_cups, water_ml, used_ratio = water_for_rice(cups, rice_type, ratio)
    if people:
        grams, _ = rice_for_people(people)
        print(f"{people} joner jonno chal: {grams} gram (motamuti {cups:.2f} cup)")
    else:
        print(f"Chal: {cups:g} cup ({cups * GRAMS_PER_CUP:.0f} gram)")
    print(f"Chal er dhoron: {rice_type} (1 cup chal e {used_ratio:g} cup pani)")
    print(f"Pani lagbe: {water_cups:.2f} cup ({water_ml:.0f} ml)")
    print("Tip: bhat beshi norom hole porer bar ratio 0.1 komiye, "
          "shokto hole 0.1 bariye try koro.")


def run_test():
    grams, cups = rice_for_people(4)
    assert grams == 300 and abs(cups - 300 / 185) < 1e-9
    water_cups, water_ml, ratio = water_for_rice(2, "sada")
    assert water_cups == 3.0 and water_ml == 720 and ratio == 1.5
    water_cups, water_ml, _ = water_for_rice(2, "brown")
    assert water_cups == 4.0 and water_ml == 960
    water_cups, _, _ = water_for_rice(3, ratio=1.8)
    assert abs(water_cups - 5.4) < 1e-9
    for bad in (lambda: rice_for_people(0),
                lambda: water_for_rice(0),
                lambda: water_for_rice(1, "unknown"),
                lambda: water_for_rice(1, ratio=0)):
        try:
            bad()
            raise AssertionError("bhul input e error asha uchit chilo")
        except ValueError:
            pass
    print("Sob test pass")


def main(argv):
    if "--test" in argv:
        run_test()
        return
    people = cups = ratio = None
    rice_type = "sada"
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--people":
            people = int(argv[i + 1]); i += 2
        elif arg == "--cups":
            cups = float(argv[i + 1]); i += 2
        elif arg == "--type":
            rice_type = argv[i + 1].lower(); i += 2
        elif arg == "--ratio":
            ratio = float(argv[i + 1]); i += 2
        else:
            print(f"Unknown option: {arg}")
            return
    if people is None and cups is None:
        people = int(input("Koy jon khabe? "))
    if cups is None:
        _, cups = rice_for_people(people)
    show(cups, rice_type, ratio, people)


if __name__ == "__main__":
    main(sys.argv[1:])
