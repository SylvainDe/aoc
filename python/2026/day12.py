# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import itertools
import os


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_room_from_line(string):
    identifier, recurs, mundane = string.split("\n\n")
    return identifier[6], (recurs.split(), mundane.split())


def get_rooms_from_lines(string):
    return dict(get_room_from_line(l) for l in string.split("\n\n\n"))


def get_rooms_from_file(file_path=top_dir + "resources/year2026_day12_input.txt"):
    with open(file_path) as f:
        return get_rooms_from_lines(f.read())

directions = ((-1, 0), (1, 0), (0, -1), (0, +1))


def get_distance_from_point_in_mundane(mundane, p):
    l = len(mundane)
    assert len(mundane[0]) == l
    distances = dict()
    next_ = [p]
    for d in itertools.count():
        if not next_:
            break
        next2 = set()
        for p in next_:
            if p not in distances:
                distances[p] = d
                x, y = p
                for dx, dy in directions:
                    x2, y2 = x+dx, y+dy
                    if 0 <= x2 < l and 0 <= y2 < l and mundane[x2][y2] == ".":
                        next2.add((x2, y2))
        next_ = next2
    return distances


def get_distances_in_mundane(mundane):
    distances = dict()
    l = len(mundane)
    assert len(mundane[0]) == l
    mid = l//2
    mids = { "N": (0, mid), "S": (l-1, mid), "W": (mid, 0), "E": (mid, l-1)}
    assert all(mundane[x][y] == "." for x, y in mids.values())
    for n, m in mids.items():
        # TODO: We could do this less often, is it worth it ?
        d_m = get_distance_from_point_in_mundane(mundane, m)
        for n2, m2 in mids.items():
            if n != n2 and m2 in d_m:
                distances[(n, n2)] = d_m[m2]
    return distances


def get_nb_steps(rooms, start="T", nb_rec_exp=8):
    mundane_distances = {i: get_distances_in_mundane(mundane) for i, (_, mundane) in rooms.items()}
    print(mundane_distances)

def run_tests():
    rooms = get_rooms_from_lines(
        """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""
    )
    print(get_nb_steps(rooms, nb_rec_exp=1))


def get_solutions():
    rooms = get_rooms_from_file()
    # print(get_nb_steps(rooms, nb_rec_exp=1))


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
