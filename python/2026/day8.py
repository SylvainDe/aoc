# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import itertools
import math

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


def get_char_backward(pos, seed):
    l = len(seed)
    while True:
        if pos < l:
            return seed[pos]
        # After iteration i (counting from 0), we have: l + ((i+1) * (i+2) // 2) chars
        # Char at position pos was generated at iteration n such that:
        #   l + (n * (n+1) // 2) < pos <= l + ((n+1) * (n+2) // 2)
        # So:
        #   n * (n+1) < 2 * (pos - l) <= (n+1) * (n+2)
        #   n² + n < 2 * (pos - l) <= n² + 3n + 2
        #   n = (sqrt(8 * (pos - l) + 1) - 1) // 2
        n = int((math.sqrt(8 * (pos - l) + 1) - 1) // 2)
        # At iteration i, char at position pos (if in the correct windows),
        # get copied to: l + (i * (i+1) // 2) + 2*i - pos
        # Hence, before it got copied at this iteration, its position was
        pos = l + (n * (n+1) // 2) + 2*n - pos


def gen_pwd_opti(params):
    seed, start, pwd_len = params
    start -= 1 # Index from 0
    return "".join(get_char_backward(p, seed) for p in range(start, start + pwd_len))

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
    assert gen_pwd_opti((seed, start + 100000000000000, pwd_len)) == "edebcaac"

def get_solutions():
    params = get_params_from_file()
    print(gen_pwd_naive(params) == "qckhtgkcntgrrkhh")
    seed, start, pwd_len = params
    print(gen_pwd_opti((seed, start + 100000000000000, pwd_len)) == "kgthkrqtncthkrqc")


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
