# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import collections

top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_str_from_file(file_path=top_dir + "resources/year2026_day2_input.txt"):
    with open(file_path) as f:
        for l in f:
            return l.strip()

waypoints = "roygbv"
waypoints = {c: i for i, c in enumerate(waypoints)}
waypoints_nb = len(waypoints)

def get_distance(pos, c):
    d = (waypoints[c] - pos) % waypoints_nb
    return waypoints_nb if d == 0 else d

def run_program(prog):
    pos = 0
    for c in prog:
        pos += get_distance(pos, c)
    return pos

def get_max_distance(prog):
    pos = 0
    instructions = collections.Counter(prog)
    while instructions:
        candidates = [(get_distance(pos, c), c) for c in instructions.keys()]
        d, c = max(candidates)
        pos += d
        count = instructions[c]
        if count == 1:
            del instructions[c]
        else:
            instructions[c] = count -1
    return pos


def run_tests():
    assert run_program("obbvb") == 16
    assert run_program("roygbv") == 11
    assert run_program("vbgyor") == 30
    assert run_program("vvvvvv") == 35
    assert get_max_distance("vrvbvg") == 33

def get_solutions():
    p = get_str_from_file()
    print(run_program(p) == 3769)
    print(get_max_distance(p) == 6175)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
