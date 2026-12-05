# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_buttons_from_line(string):
    return string.replace("[", "").replace("]", "").split(" ")


def get_buttons_from_file(file_path=top_dir + "resources/year2026_day5_input.txt"):
    with open(file_path) as f:
        for l in f:
            return get_buttons_from_line(l.strip())


def apply_button(button, nb):
    if button.startswith("*"):
        return nb * int(button[1:])
    if button.startswith("/"):
        return nb // int(button[1:])
    if button == "oct":
        return int(oct(nb)[2:])
    if button == "bksp":
        return nb // 10
    a, sep, b = button.partition("->")
    if sep == "->":
        return int(str(nb).replace(a, b))
    return nb * 10 + int(button)


def apply_safety_button(button, nb):
     ret = apply_button(button, nb)
     return nb if ret > 9999 else ret


def get_numbers_with_nb_pressed(buttons, nb=3, start=0):
    nbs = set([0])
    for i in range(nb):
        nbs = set(apply_button(b, n) for n in nbs for b in buttons)
    return sum(nbs)


def get_numbers_with_nb_pressed2(buttons, start=0):
    nbs = set([0])
    while True:
        nbs2 = set(apply_safety_button(b, n) for n in nbs for b in buttons)
        if nbs2 == nbs:
            return sum(nbs)
        nbs = nbs2


def run_tests():
    buttons = get_buttons_from_line("[9] [*9] [/2] [1->9] [oct] [bksp]")
    assert apply_button("3", 0) == 3
    assert apply_button("3", 3) == 33
    assert apply_button("*11", 0) == 0
    assert apply_button("*11", 123) == 1353
    assert apply_button("/7", 118) == 16
    assert apply_button("/7", 16) == 2
    assert apply_button("1->8", 101) == 808
    assert apply_button("0->8", 0) == 8
    assert apply_button("oct", 123) == 173
    assert apply_button("oct", 173) == 255
    assert apply_button("bksp", 26) == 2
    assert apply_button("bksp", 2) == 0
    assert apply_button("bksp", 0) == 0
    assert get_numbers_with_nb_pressed(buttons) == 4268
    assert apply_safety_button("*2", 4096) == 8192
    assert apply_safety_button("*2", 8192) == 8192
    assert get_numbers_with_nb_pressed2(buttons) == 35332647


def get_solutions():
    buttons = get_buttons_from_file()
    print(get_numbers_with_nb_pressed(buttons) == 22743)
    print(get_numbers_with_nb_pressed2(buttons) == 42939414)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
