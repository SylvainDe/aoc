# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import itertools

top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_2d_points_from_string(string):
    return {
        (i, j)
        for i, l in enumerate(string.splitlines())
        for j, c in enumerate(l)
        if c == "#"
    }


def get_2d_points_from_file(file_path=top_dir + "resources/year2026_day3_input.txt"):
    with open(file_path) as f:
        return get_2d_points_from_string(f.read())

def find_straight_squares(points):
    lines = dict()
    for i, j in points:
        lines.setdefault(i, set()).add(j)
    for i, pts in lines.items():
        for a, b in itertools.combinations(sorted(pts), 2):
            d = b - a
            candidates = lines.get(i + d, [])
            if a in candidates and b in candidates:
                yield a, d

def find_rotated_squares(points):
    for i, j in itertools.permutations(points, 2):
        (ix, iy), (jx, jy) = i, j
        dx, dy = ix - jx, iy - jy
        k, l = (ix + dy, iy - dx), (jx + dy, jy - dx)
        if min([i, j, k, l]) == i and k in points and l in points:
            yield i, j, k, l

def run_tests():
    trees5 = get_2d_points_from_string(
        """#.#.#
.....
#.#.#
.....
#.#.#"""
    )
    assert len(list(find_straight_squares(trees5))) == 5
    trees30 = get_2d_points_from_string(
        """#####
#####
#####
#####
#####"""
    )
    assert len(list(find_straight_squares(trees30))) == 30
    trees1 = get_2d_points_from_string("""#...#
.....
.....
.....
#...#""")
    assert len(list(find_rotated_squares(trees1))) == 1
    trees1 = get_2d_points_from_string(""".#...
....#
.....
#....
...#.""")
    assert len(list(find_rotated_squares(trees1))) == 1
    trees5 = get_2d_points_from_string("""#.###
.##.#
##.##
.#.#.
.##.#""")
    assert len(list(find_rotated_squares(trees5))) == 5
    trees196 = get_2d_points_from_string(
        """#######
#######
#######
#######
#######
#######
#######"""
    )
    assert len(list(find_rotated_squares(trees196))) == 196

def get_solutions():
    trees = get_2d_points_from_file()
    print(len(list(find_straight_squares(trees))) == 405)
    print(len(list(find_rotated_squares(trees))) == 2433)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
