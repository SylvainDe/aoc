# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_room_from_line(string):
    identifier, recurs, mundane = string.split("\n\n")
    return identifier[6], recurs, mundane


def get_rooms_from_lines(string):
    return [get_room_from_line(l) for l in string.split("\n\n\n")]


def get_rooms_from_file(file_path=top_dir + "resources/year2026_day12_input.txt"):
    with open(file_path) as f:
        return get_rooms_from_lines(f.read())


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


def get_solutions():
    rooms = get_rooms_from_file()


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
