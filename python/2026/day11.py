# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import re

top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"

cond_re = r"( if acc ([<>]) (-?\d+))?"
instr1_re = r"acc = acc \+ (-?\d+)" + cond_re
instr2_re = r"acc = (-?\d+) - acc" + cond_re

def get_instruction_from_line(string):
    m = re.match(instr1_re, string)
    if m is not None:
        n, comp, op_comp, val_comp = m.groups()
        acc_coef = 1
    else:
        m = re.match(instr2_re, string)
        if m is not None:
            n, comp, op_comp, val_comp = m.groups()
            acc_coef = -1
        else:
            assert False
    return (acc_coef, int(n), None if comp is None else (op_comp, int(val_comp)))


def get_instructions_from_lines(string):
    return [get_instruction_from_line(l) for l in string.splitlines()]


def get_instructions_from_file(file_path=top_dir + "resources/year2026_day11_input.txt"):
    with open(file_path) as f:
        return get_instructions_from_lines(f.read())


def eval_comp(comp, val):
    if comp is None:
        return True
    op_comp, val_comp = comp
    if op_comp == ">":
        return val > val_comp
    if op_comp == "<":
        return val < val_comp
    assert False

def run_instuction(instruction, val):
    acc_coef, n, comp = instruction
    if eval_comp(comp, val):
        val = val * acc_coef + n
    return val


def run_instuctions(instructions, val=2026):
    for i in instructions:
        val = run_instuction(i, val)
    return val


def run_instuction_backward(instruction, val):
    acc_coef, n, comp = instruction
    before = (val - n) * acc_coef
    ret = set()
    if eval_comp(comp, before):
        ret.add(before)
    if not eval_comp(comp, val):
        ret.add(val)
    assert all(run_instuction(instruction, v) == val for v in ret)
    return ret


def run_instuctions_backward(instructions, val=2026):
    vals = set([val])
    for idx, i in enumerate(reversed(instructions)):
        print(idx, "/", len(instructions), len(vals))
        vals2 = set()
        for v in vals:
            vals2.update(run_instuction_backward(i, v))
        vals = vals2
    return vals


def run_tests():
    instructions = get_instructions_from_lines(
        """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
    )
    assert run_instuctions(instructions) == 3545
    assert sorted(run_instuctions_backward(instructions)) == [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447, 448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477, 478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507]


def get_solutions():
    instructions = get_instructions_from_file()
    print(run_instuctions(instructions) == 21287311)
    # TODO: Too slow: print(len(run_instuctions_backward(instructions)))


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
