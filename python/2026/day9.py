# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import itertools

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

up = (-1, 0)
down = (1, 0)
right = (0, 1)
left = (0, -1)

directions = (up, down, right, left)

tile_directions = {
    '|': (up, down),
    '-': (left, right),
    'F': (down, right),
    '7': (down, left),
    'L': (up, right),
    'J': (up, left),
}

directions_to_tiles = dict()
for t, (dir1, dir2) in tile_directions.items():
    directions_to_tiles[(dir1, dir2)] = t
    directions_to_tiles[(dir2, dir1)] = t

def time_to_print_board(tiles):
    return sum((i + 1 + 1000 * j) * time_to_print_tile[t] for (i, j), t in tiles.items())


def print_tiles(tiles):
    i_vals = [i for i, _ in tiles]
    j_vals = [j for _, j in tiles]
    j_range = list(range(min(j_vals), max(j_vals) + 1))
    print("  " + "".join(str((j//100) % 10) for j in j_range))
    print("  " + "".join(str((j//10) % 10) for j in j_range))
    print("  " + "".join(str(j % 10) for j in j_range))
    for i in range(min(i_vals), max(i_vals) + 1):
        print(str(i) + " " + "".join(tiles.get((i, j), "#") for j in j_range))


def repair_tiles(tiles, strict=True):
    tiles = dict(tiles)
    to_check = set(tiles.keys())
    while to_check:
        p = to_check.pop()
        if tiles[p] != '.':
            continue
        links, unknown = find_links_and_unknown(p, tiles, strict)
        if len(links) == 2 or len(unknown) + len(links) == 2:
            x, y = p
            # Unknown can be determined
            to_check.update((x + dx, y + dy) for dx, dy in unknown)
            if len(links) != 2:
                links.extend(unknown)
            c = directions_to_tiles[tuple(links)]
            tiles[p] = c
    return tiles


def repair_loop(tiles):
    tiles = repair_tiles(tiles, strict=False)
    if not check_tiles_consistency(tiles) or not check_tiles_loop(tiles):
        return None
    candidates = dict()
    for p, t in tiles.items():
        if t == '.':
            links, unknown = find_links_and_unknown(p, tiles)
            if len(links) == 0:
                options = [directions_to_tiles[comb] for comb in itertools.combinations(unknown, 2)]
            else:
                assert len(links) == 1
                link = links[0]
                options = [directions_to_tiles[(link, u)] for u in unknown]
            candidates[p] = options
    if not candidates:
        return tiles
    p, options = min(candidates.items(), key=lambda t: len(t[1]))
    # print("Will try options", options, "for", p, "(", len(candidates), "values unknown)")
    for op in options:
        tiles2 = dict(tiles)
        tiles2[p] = op
        tiles2 = repair_loop(tiles2)
        if tiles2 is not None:
            return tiles2
    return None


def find_links_and_unknown(p, tiles, strict=True):
    x, y = p
    links = []
    unknown = []
    for d in directions:
        dx, dy = d
        p2 = (x + dx, y + dy)
        t2 = tiles.get(p2, None)
        if t2 is not None:
            if t2 == '.':
                unknown.append(d)
            elif (-dx, -dy) in tile_directions[t2]:
                links.append(d)
    # These should be true but may not be when trying things
    if strict:
        assert 0 <= len(links) <= 2
        assert len(unknown) + len(links) >= 2
    return links, unknown


def get_neighbours(pos, t):
    x, y = pos
    return [(x + dx, y + dy) for dx, dy in tile_directions[t]]


def check_tiles_consistency(tiles):
    for p, t in tiles.items():
        links, unknown = find_links_and_unknown(p, tiles, strict=False)
        if len(links) > 2:
            return False
        if len(links) + len(unknown) < 2:
            return False
        if t != '.':
            for n in get_neighbours(p, t):
                t2 = tiles[n]
                if t2 == '.':
                    continue
                if p not in get_neighbours(n, t2):
                    return False
    return True

def check_tiles_loop(tiles):
    seen = set()
    for p in tiles:
        if p in seen:
            continue
        seen.add(p)
        loop = set()
        prev = None
        # Follow the loop
        while True:
            if p in loop:
                return len(loop) == len(tiles)
            loop.add(p)
            t = tiles[p]
            if t == ".":
                seen.update(loop)
                break
            n = [n for n in get_neighbours(p, t) if n != prev][0]
            prev, p = p, n
    # No loop found - assume everything is valid so far
    return True


def run_tests():
    tiles1 = get_tiles_from_string(
        """...#..
......
F...F.
L..7..
......
...#..""")
    tiles1_repaired = get_tiles_from_string(
        """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""")
    assert repair_tiles(tiles1) == tiles1_repaired

    tiles2 = get_tiles_from_string(
        """F-7
|#|
L-J"""
    )
    assert time_to_print_board(tiles2) == 50104

    tiles3 = get_tiles_from_string(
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
    tiles3_repaired = get_tiles_from_string(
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
    assert repair_tiles(tiles3) == tiles3_repaired
    assert time_to_print_board(tiles3_repaired) == 1853455

    tiles1_loop = get_tiles_from_string(
        """F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ""")
    assert repair_loop(tiles1) == tiles1_loop
    assert time_to_print_board(tiles1_loop) == 662985

    tiles3_loop = get_tiles_from_string(
        """F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J""")
    assert repair_loop(tiles3) == tiles3_loop
    assert time_to_print_board(tiles3_loop) == 2663193

    # Personal tests for check_tiles_loop
    tiles_loop_fail = get_tiles_from_string(
            """F7.
LJ.""")
    tiles_loop_success = get_tiles_from_string(
            """F7
LJ""")
    tiles_loop_success2 = get_tiles_from_string(
            """F7
L.""")
    assert not check_tiles_loop(tiles_loop_fail)
    assert check_tiles_loop(tiles_loop_success)
    assert check_tiles_loop(tiles_loop_success2)


def get_solutions():
    tiles = get_tiles_from_file()
    print(time_to_print_board(repair_tiles(tiles)) == 8088006628)
    # Works but is slow: print(time_to_print_board(repair_loop(tiles)) == 8770222102)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
