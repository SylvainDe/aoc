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
        return i, "AT", int(x), int(y)
    m = re.match(from_re, string)
    if m is not None:
        i1, dx, dy, i2 = m.groups()
        return i1, "FROM", int(dx), int(dy), i2
    m = re.match(between_re, string)
    if m is not None:
        i, i1, i2 = m.groups()
        return i, "BETWEEN", i1, i2
    assert False


def get_instructions_from_lines(string):
    return [get_instruction_from_line(l) for l in string.splitlines()]


def get_instructions_from_file(file_path=top_dir + "resources/year2026_day7_input.txt"):
    with open(file_path) as f:
        return get_instructions_from_lines(f.read())


def get_position(instructions, target="SHOVEL"):
    # First check
    print(len(instructions), len(set(i[0] for i in instructions)))
    # Of course, this is valid on small input but not real input...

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
    print(get_position(instructions))


def get_solutions():
    instructions = get_instructions_from_file()
    print(get_position(instructions))


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
