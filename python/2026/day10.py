# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import functools
import itertools
import operator
import os



top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_region_from_string(string):
    return {
        (i, j): c
        for i, l in enumerate(string.splitlines())
        for j, c in enumerate(l)
        if c != '#'
    }


def get_map_from_lines(string):
    return [get_region_from_string(s) for s in string.split("\n\n")]


def get_map_from_file(file_path=top_dir + "resources/year2026_day10_input.txt"):
    with open(file_path) as f:
        return get_map_from_lines(f.read())


directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
]


def get_neighbours(pos):
    x, y = pos
    return [(x + dx, y + dy) for dx, dy in directions]


def find_nearest(pos, target, region):
    distances = dict()
    positions = set([pos])
    for distance in itertools.count():
        positions2 = set()
        for p in positions:
            if p in distances:
                continue
            elif region[p] == target:
                return distance
            else:
                distances[p] = distance
                for n in get_neighbours(p):
                    if n in region:
                        positions2.add(n)
        positions = positions2


def get_nb_instructions(region):
    # TODO: here we do not check that robot do not mess with each other but we could/should
    return sum(find_nearest(pos, "S", region) for pos, c in region.items() if c == '@')


def mult(iterable, start=1):
    """Returns the product of an iterable - like the sum builtin."""
    return functools.reduce(operator.mul, iterable, start)


def part1(map_):
    return mult(get_nb_instructions(r) for r in map_)


def run_tests():
    map_ = get_map_from_lines(
        """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
    )
    assert part1(map_) == 48384


def get_solutions():
    map_ = get_map_from_file()
    print(part1(map_) == 41733120000)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
