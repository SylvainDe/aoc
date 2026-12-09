# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_tiles_from_string(string):
    return {
        (i, j): c
        for i, l in enumerate(string.splitlines())
        for j, c in enumerate(l)
        if c != "#"
    }


def get_tiles_from_file(file_path=top_dir + "resources/year2026_day9_input.txt"):
    with open(file_path) as f:
        return get_tiles_from_string(f.read())


time_to_print_tile = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
}


def time_to_print_board(tiles):
    return sum((i + 1 + 1000 * j) * time_to_print_tile[t] for (i, j), t in tiles.items())


def run_tests():
    tiles = get_tiles_from_string(
        """F-7
|#|
L-J"""
    )
    assert time_to_print_board(tiles) == 50104
    tiles = get_tiles_from_string(
        """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
    )
    tiles = get_tiles_from_string(
        """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""
    )
    assert time_to_print_board(tiles) == 1853455


def get_solutions():
    tiles = get_tiles_from_file()


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
