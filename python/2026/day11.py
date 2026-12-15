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

def run_instruction(instruction, val):
    acc_coef, n, comp = instruction
    if eval_comp(comp, val):
        val = val * acc_coef + n
    return val


def run_instructions(instructions, val=2026):
    for i in instructions:
        val = run_instruction(i, val)
    return val


def run_instruction_backward(instruction, val):
    acc_coef, n, comp = instruction
    before = (val - n) * acc_coef
    ret = set()
    if eval_comp(comp, before):
        ret.add(before)
    if not eval_comp(comp, val):
        ret.add(val)
    assert all(run_instruction(instruction, v) == val for v in ret)
    return ret


def run_instructions_backward(instructions, val=2026):
    vals = set([val])
    for idx, i in enumerate(reversed(instructions)):
        vals2 = set()
        for v in vals:
            vals2.update(run_instruction_backward(i, v))
        vals = vals2
    return vals


def restrict_range_from_comp(comp, r, expected_val=True):
    if comp is None:
        return r if expected_val else (0, -1)
    beg, end = r
    assert beg <= end
    op_comp, val_comp = comp
    if beg <= val_comp <= end:
        if op_comp == ">":
            return (val_comp+1, end) if expected_val else (beg, val_comp)
        if op_comp == "<":
            return (beg, val_comp-1) if expected_val else (val_comp, end)
    else:
        if op_comp == ">":
            return r if (beg > val_comp) == expected_val else (0, -1)
        if op_comp == "<":
            return r if (end < val_comp) == expected_val else (0, -1)
    assert False


def run_instruction_backward_on_range(instruction, r):
    beg, end = r
    acc_coef, n, comp = instruction
    before = tuple(sorted(((val - n) * acc_coef for val in r)))
    ret = set()
    (beg1, end1) = restrict_range_from_comp(comp, before, True)
    if beg1 <= end1:
        ret.add((beg1, end1))
    (beg2, end2) = restrict_range_from_comp(comp, r, False)
    if beg2 <= end2:
        ret.add((beg2, end2))
    return ret


def merge_ranges(ranges):
    if not ranges:
        return []
    ret = []
    beg1, end1 = None, None
    for beg2, end2 in sorted(ranges):
        if beg1 is None:
            beg1, end1 = beg2, end2
            continue
        assert beg1 <= beg2 <= end2
        # Can be merged
        if beg2 <= end1 + 1:
            end1 = max(end1, end2)
        else:
            ret.append((beg1, end1))
            beg1, end1 = beg2, end2
    ret.append((beg1, end1))
    return ret


def run_instructions_backward_with_ranges(instructions, val=2026):
    # Maybe using we should have gone for another representation like:
    # [(val, val+1)] to be able to represent empty ranges...
    ranges = [(val, val)]
    for idx, i in enumerate(reversed(instructions)):
        ranges2 = set()
        for r in ranges:
            ranges2.update(run_instruction_backward_on_range(i, r))
        ranges = merge_ranges(ranges2)
    return sum((e - b + 1) for b, e in ranges)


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
    assert run_instructions(instructions) == 3545
    ret = [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447, 448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477, 478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507]
    assert sorted(run_instructions_backward(instructions)) == ret
    assert run_instructions_backward_with_ranges(instructions) == len(ret)

    # Test merge_ranges
    assert merge_ranges([]) == []
    assert merge_ranges([(0, 5)]) == [(0, 5)]
    assert merge_ranges([(0, 5), (0, 5)]) == [(0, 5)]
    assert merge_ranges([(0, 5), (1, 4)]) == [(0, 5)]
    assert merge_ranges([(0, 5), (4, 10)]) == [(0, 10)]
    assert merge_ranges([(0, 5), (5, 10)]) == [(0, 10)]
    assert merge_ranges([(0, 5), (6, 10)]) == [(0, 10)]
    assert merge_ranges([(0, 5), (7, 10)]) == [(0, 5), (7, 10)]
    assert merge_ranges([(0, 0), (1, 1)]) == [(0, 1)]
    assert merge_ranges([(0, 0), (2, 2)]) == [(0, 0), (2, 2)]

    # Test restrict_range_from_comp
    # Comparison is None
    assert restrict_range_from_comp(None, (1, 3), True) == (1, 3)
    assert restrict_range_from_comp(None, (1, 3), False) == (0, -1)
    # Comparison is above/below the full range
    assert restrict_range_from_comp((">", 0), (1, 3), True) == (1, 3)
    assert restrict_range_from_comp((">", 0), (1, 3), False) == (0, -1)
    assert restrict_range_from_comp(("<", 5), (1, 3), True) == (1, 3)
    assert restrict_range_from_comp(("<", 5), (1, 3), False) == (0, -1)
    # Comparison on a range with a single item
    assert restrict_range_from_comp((">", 0), (1, 1), True) == (1, 1)
    assert restrict_range_from_comp((">", 0), (1, 1), False) == (0, -1)
    assert restrict_range_from_comp((">", 1), (1, 1), True) == (2, 1)
    assert restrict_range_from_comp((">", 1), (1, 1), False) == (1, 1)
    assert restrict_range_from_comp((">", 2), (1, 1), True) == (0, -1)
    assert restrict_range_from_comp((">", 2), (1, 1), False) == (1, 1)
    assert restrict_range_from_comp(("<", 0), (1, 1), True) == (0, -1)
    assert restrict_range_from_comp(("<", 0), (1, 1), False) == (1, 1)
    assert restrict_range_from_comp(("<", 1), (1, 1), True) == (1, 0)
    assert restrict_range_from_comp(("<", 1), (1, 1), False) == (1, 1)
    assert restrict_range_from_comp(("<", 2), (1, 1), True) == (1, 1)
    assert restrict_range_from_comp(("<", 2), (1, 1), False) == (0, -1)
    # Comparison from somewhere in the range
    assert restrict_range_from_comp((">", 1), (1, 4), True) == (2, 4)
    assert restrict_range_from_comp((">", 1), (1, 4), False) == (1, 1)
    assert restrict_range_from_comp((">", 2), (1, 4), True) == (3, 4)
    assert restrict_range_from_comp((">", 2), (1, 4), False) == (1, 2)
    assert restrict_range_from_comp((">", 3), (1, 4), True) == (4, 4)
    assert restrict_range_from_comp((">", 3), (1, 4), False) == (1, 3)
    assert restrict_range_from_comp((">", 4), (1, 4), True) == (5, 4)
    assert restrict_range_from_comp((">", 4), (1, 4), False) == (1, 4)
    assert restrict_range_from_comp(("<", 1), (1, 4), True) == (1, 0)
    assert restrict_range_from_comp(("<", 1), (1, 4), False) == (1, 4)
    assert restrict_range_from_comp(("<", 2), (1, 4), True) == (1, 1)
    assert restrict_range_from_comp(("<", 2), (1, 4), False) == (2, 4)
    assert restrict_range_from_comp(("<", 3), (1, 4), True) == (1, 2)
    assert restrict_range_from_comp(("<", 3), (1, 4), False) == (3, 4)
    assert restrict_range_from_comp(("<", 4), (1, 4), True) == (1, 3)
    assert restrict_range_from_comp(("<", 4), (1, 4), False) == (4, 4)



def get_solutions():
    instructions = get_instructions_from_file()
    print(run_instructions(instructions) == 21287311)
    print(run_instructions_backward_with_ranges(instructions) == 163773742155016)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
