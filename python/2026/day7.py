# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import re


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


at_re = r"(.*) is at (-?\d+),(-?\d+)"
from_re = r"(.*) is ([-+]\d+),([-+]\d+) from (.*)"
between_re = r"(.*) is between (.*) and (.*)"


def get_instruction_from_line(string):
    m = re.match(at_re, string)
    if m is not None:
        i, x, y = m.groups()
        return "AT", (i, int(x), int(y))
    m = re.match(from_re, string)
    if m is not None:
        i1, dx, dy, i2 = m.groups()
        return "FROM", (i1, int(dx), int(dy), i2)
    m = re.match(between_re, string)
    if m is not None:
        i, i1, i2 = m.groups()
        return "BETWEEN", (i, i1, i2)
    assert False


def get_instructions_from_lines(string):
    return [get_instruction_from_line(l) for l in string.splitlines()]


def get_instructions_from_file(file_path=top_dir + "resources/year2026_day7_input.txt"):
    with open(file_path) as f:
        return get_instructions_from_lines(f.read())


def sum_p(p1, p2):
    return tuple(c1 + c2 for c1, c2 in zip(p1, p2))


def mul_p(p, n):
    return tuple(c * n  for c in p)


def compute_from_known_points(ab, rels, known):
    ret = ab
    for p, coef in rels.items():
        pos = known.get(p)
        if pos is None:
            return None
        ret = sum_p(ret, mul_p(pos, coef))
    return ret


def get_position(instructions, target="SHOVEL"):
    new = dict()
    points_instr = dict()
    o = (0, 0)
    for cmd, data in instructions:
        if cmd == "AT":
            i, x, y = data
            new[i] = (x, y)
        elif cmd == "FROM":
            i1, dx, dy, i2 = data
            points_instr.setdefault(i1, []).append(((dx, dy), { i2: 1 }))
            points_instr.setdefault(i2, []).append(((dx, dy), { i1: 1 }))
            pass
        elif cmd == "BETWEEN":
            m, a, b = data
            points_instr.setdefault(m, []).append((o, { a: .5, b: .5 }))
            points_instr.setdefault(a, []).append((o, { m: 2, b: -1 }))
            points_instr.setdefault(b, []).append((o, { m: 2, a: -1 }))
        else:
            assert False
    known = dict()
    while new:
        new2 = dict()
        for i, pos in new.items():
            if i == target:
                return tuple(int(c) for c in pos)
            known[i] = pos
        for i, lst in points_instr.items():
            if i not in known:
                for ab, rels in lst:
                    pos = compute_from_known_points(ab, rels, known)
                    if pos is not None:
                        new2[i] = pos
                        break
        new = new2
    # print("Could not find ", target)
    # print("Known: " + str(known.keys()))
    # print("Unknown: " + str([i for i in points_instr.keys() if i not in known]))


def run_tests():
    instructions = get_instructions_from_lines(
        """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
    )
    assert get_position(instructions) == (10185, 13797)


def get_solutions():
    instructions = get_instructions_from_file()
    print(get_position(instructions) == (11866, 13526))
    print(get_position(instructions, target="X"))


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
