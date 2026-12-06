# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os
import itertools

top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_wire_from_line(string):
    light, lst = string.split("-")
    return int(light), [int(l) for l in lst.split(",")]


def get_wires_from_lines(string):
    return [get_wire_from_line(l) for l in string.splitlines()]


def get_wires_from_file(file_path=top_dir + "resources/year2026_day6_input.txt"):
    with open(file_path) as f:
        return get_wires_from_lines(f.read())


def find_corners(links):
    return [l for l, lst in links.items() if 1 <= len(lst) <= 2]


def remove_lights(links, to_remove):
    to_remove = set(to_remove)
    return {l: [l2 for l2 in lst if l2 not in to_remove] for l, lst in links.items() if l not in to_remove}


def get_links(wires):
    links = dict()
    for l, lst in wires:
        for l2 in lst:
            links.setdefault(l, []).append(l2)
            links.setdefault(l2, []).append(l)
    return links

def find_center(wires):
    links = get_links(wires)
    while True:
        c = find_corners(links)
        if len(c) <= 1:
            return list(links.keys())[0]
        links = remove_lights(links, c)


def dist(p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    return abs(x1 - x2) + abs(y1 - y2)


def find_distances(links, p):
     distances = dict()
     points = set([p])
     for i in itertools.count():
          points2 = set()
          for p in points:
              assert p not in distances
              distances[p] = i
              points2.update(links[p])
          points = {p for p in points2 if p not in distances}
          if not points:
              return distances


def find_grid(wires, known_positions, target):
    links = get_links(wires)
    # Check scale is valid
    for (i1, p1), (i2, p2) in itertools.combinations(known_positions.items(), 2):
        assert find_distances(links, i1)[i2] ==  dist(p1, p2)
    # Find distances to target
    target_dist = find_distances(links, target)
    # Find closest
    d, (x, y) = min((target_dist[i], pos) for (i, pos) in known_positions.items())
    candidates = set()
    for dx in range(d + 1):
        dy = d - dx
        for sx, sy in itertools.product([-1, 1], repeat=2):
            candidates.add((x + sx * dx, y + sy * dy))
    for (i, pos) in known_positions.items():
        candidates = set(c for c in candidates if target_dist[i] == dist(pos, c))
    if len(candidates) == 1:
        return candidates.pop()
    else:
        # TODO: Distances are not precise enough. I guess we have to build the
        # full grid :'(
        print("Ambiguous for ", target, candidates)


def run_tests():
    wires = get_wires_from_lines(
        """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
    )
    assert find_center(wires) ==  6
    assert find_grid(wires, known_positions={1: (11, 20), 2: (10, 22), 3: (12, 20)}, target=7) == (12, 22)


def get_solutions():
    wires = get_wires_from_file()
    # TODO: print(find_center(wires) == 551)
    print(find_grid(wires, known_positions={1: (47, 30), 2: (29, 59), 3: (56, 35)}, target=2026))


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
