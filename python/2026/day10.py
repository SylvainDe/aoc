# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import functools
import heapq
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


# This solution works but is way too slow.
# A strategy should be put in place to put priority on
# solution going in the correct direction and/or getting
# rid of useless moves
def get_nb_instructions_with_broadcast_naive(region):
    # TODO: here we do not check that robot do not mess with each other but we could/should
    distances = dict()
    positions = set([tuple(sorted(pos for pos, c in region.items() if c == '@'))])
    for distance in itertools.count():
        positions2 = set()
        for p in positions:
            if p in distances:
                continue
            elif all(region[pos] == 'S' for pos in p):
                return distance
            else:
                # print(p, distance, [region[pos] for pos in p])
                # input()
                distances[p] = distance
                for dx, dy in directions:
                    n = [(x + dx, y + dy) for x, y in p]
                    positions2.add(tuple(sorted(neigh if neigh in region else pos for neigh, pos in zip(n, p))))
        positions = positions2
    return 0


# Maybe this could be cached somehow...
def get_optimistic_heuristic(positions, region, target):
    return max(find_nearest(pos, target, region) for pos in positions)


def get_nb_instructions_with_broadcast(region, target='S'):
    # TODO: here we do not check that robot do not mess with each other but we could/should
    distances = dict()
    positions = tuple(sorted(pos for pos, c in region.items() if c == '@'))
    d = 0
    # (optimistic distance (including already done), -current distance, positions)
    heap = [(d + get_optimistic_heuristic(positions, region, target), -d, positions)]
    prev_opti_dist = 0
    while heap:
        optimistic_d, d, positions = heapq.heappop(heap)
        d *= -1
        if prev_opti_dist != optimistic_d:
            # print("Optimistic d:", optimistic_d, "Distance so far:", d, "Heap size:", len(heap))
            prev_opti_dist = optimistic_d
        if positions in distances and d >= distances[positions]:
            continue
        if optimistic_d == d:
            assert all(region[pos] == target for pos in positions)
            return d
        distances[positions] = d
        d2 = d + 1
        for dx, dy in directions:
            neigh = [(x + dx, y + dy) for x, y in positions]
            positions2 = tuple(sorted(n if n in region else p for n, p in zip(neigh, positions)))
            optimistic_d2 = d2 + get_optimistic_heuristic(positions2, region, target)
            heapq.heappush(heap, (optimistic_d2, -d2, positions2))
    assert False

def mult(iterable, start=1):
    """Returns the product of an iterable - like the sum builtin."""
    return functools.reduce(operator.mul, iterable, start)


def get_region_product(map_, func):
    return mult(func(r) for r in map_)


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
    assert get_region_product(map_, func=get_nb_instructions) == 48384
    for m, r in zip(map_, [21, 16, 34]):
        assert get_nb_instructions_with_broadcast_naive(m) == r
        assert get_nb_instructions_with_broadcast(m) == r
    assert get_region_product(map_, func=get_nb_instructions_with_broadcast_naive) == 21 * 16 * 34
    assert get_region_product(map_, func=get_nb_instructions_with_broadcast) == 21 * 16 * 34


def get_solutions():
    map_ = get_map_from_file()
    print(get_region_product(map_, func=get_nb_instructions) == 41733120000)
    # Works but is very slow:
    # print(get_region_product(map_, func=get_nb_instructions_with_broadcast) == 928742400)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
