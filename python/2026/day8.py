# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import itertools


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_param_from_line(string):
    return string.split(": ")[-1]


def get_params_from_lines(string):
    seed, start, l = (get_param_from_line(l) for l in string.splitlines())
    return seed, int(start), int(l)


def get_params_from_file(file_path=top_dir + "resources/year2026_day8_input.txt"):
    with open(file_path) as f:
        return get_params_from_lines(f.read())

def gen_pwd(params):
    seed, start, l = params
    needed_l = start + l
    for i in itertools.count(1):
        if len(seed) > needed_l:
            return seed[start-1:needed_l-1]
        seed += "".join(reversed(seed[i-1:2*i-1]))

def run_tests():
    params = get_params_from_lines(
        """Seed: abcde
Password start: 60
Password length: 8
"""
    )
    assert gen_pwd(params) == "dceacbed"

def get_solutions():
    params = get_params_from_file()
    print(gen_pwd(params) == "qckhtgkcntgrrkhh")


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
