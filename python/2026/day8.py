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


def gen_pwd_naive(params):
    seed, start, pwd_len = params
    start -= 1 # Index from 0
    needed_l = start + pwd_len
    for i in itertools.count():
        if len(seed) >= needed_l:
            return seed[start:needed_l]
        seed += "".join(reversed(seed[i:2*i+1]))



def gen_pwd_opti(params):  # Work in progress
    seed, start, pwd_len = params
    start -= 1 # Index from 0
    needed_l = start + pwd_len
    initial_len = len(seed)
    # Trying to find if we can generate the positions where an initial value will be
    # This is still waaaaay too slow but this could be a good basis for future maths
    example_idx = 2
    example_c = seed[example_idx]
    example_known = [idx for idx, c in enumerate(seed) if c == example_c]
    for i in itertools.count():
        # Trying to find explicit formula
        leng = len(seed)
        assert leng == initial_len + (i * (i+1) // 2)
        if leng >= needed_l:
            return seed[start:needed_l]
        added = seed[i:2*i+1]
        added_rev = "".join(reversed(added))
        seed += added_rev
        # Checking various relationships (where off-by-one errors are way too easy)
        # In particular, at iteration i, a value at position idx (in the window (i, 2i))
        # will end up being copied at a position which can be computed. Other values are
        # not copied.
        # Could we try to work backward from here ? By computing the iteration number first ?
        for idx in range(i, 2 * i + 1):
            assert seed[idx] == added[idx - i]
            assert seed[idx] == added_rev[2*i - idx]
            assert seed[idx] == seed[leng + 2*i - idx]
            assert seed[idx] == seed[initial_len + (i * (i+1) // 2) + 2*i - idx]
        for idx in reversed(example_known):
            if idx < i:
                break
            if idx <= 2 * i:
                example_known.append(leng + 2 * i - idx)
        assert len(seed) == initial_len + ((i+1) * (i+2) // 2)
        assert example_known == [idx for idx, c in enumerate(seed) if c == example_c]


def run_tests():
    params = get_params_from_lines(
        """Seed: abcde
Password start: 60
Password length: 8
"""
    )
    assert gen_pwd_naive(params) == "dceacbed"
    assert gen_pwd_opti(params) == "dceacbed"
    seed, start, pwd_len = params
    # gen_pwd_opti((seed, start + 100000000000000, pwd_len))

def get_solutions():
    params = get_params_from_file()
    print(gen_pwd_naive(params) == "qckhtgkcntgrrkhh")
    seed, start, pwd_len = params
    # gen_pwd_opti((seed, start + 100000000000000, pwd_len))


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
