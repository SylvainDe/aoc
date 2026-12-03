# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import functools
import operator
import os
import collections


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_nbs_from_lines(string):
    return [int(l) for l in string.splitlines()]


def get_nbs_from_file(file_path=top_dir + "resources/year2026_day1_input.txt"):
    with open(file_path) as f:
        return get_nbs_from_lines(f.read())


def mult(iterable, start=1):
    """Returns the product of an iterable - like the sum builtin."""
    return functools.reduce(operator.mul, iterable, start)


def get_most_common(nbs):
    return mult(i for i, _ in collections.Counter(nbs).most_common(3))


def get_least_common(nbs):
    return mult(i for i, _ in collections.Counter(nbs).most_common()[-3:])


def run_tests():
    nbs = get_nbs_from_lines(
        """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
    )
    assert get_most_common(nbs) == 186276
    assert get_least_common(nbs) == 193050


def get_solutions():
    nbs = get_nbs_from_file()
    print(get_most_common(nbs) == 329571312)
    print(get_least_common(nbs) == 158870400)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
