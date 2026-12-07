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

def find_center(links):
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


def find_possible_positions(links, known_positions, target):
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
    return candidates

def find_grid(links, known_positions, target):
    # Check scale is valid
    for (i1, p1), (i2, p2) in itertools.combinations(known_positions.items(), 2):
        assert find_distances(links, i1)[i2] ==  dist(p1, p2)
    # Check easy way
    candidates = find_possible_positions(links, known_positions, target)
    if len(candidates) == 1:
        return candidates.pop()
    # Try to identify corners and learn from here
    corners = find_corners(links)
    c0 = corners[0]
    corner_distances = find_distances(links, corners[0])
    opposite = max(corners, key=lambda c: corner_distances[c])
    adj = [c for c in corners if c not in (c0, opposite)][0]
    dist_adj = corner_distances[adj]
    cand_c0 = find_possible_positions(links, known_positions, c0)
    cand_adj = find_possible_positions(links, known_positions, adj)
    new_cands = []
    for pos0 in cand_c0:
        i0, j0 = pos0
        for pos1 in cand_adj:
            i1, j1 = pos1
            di, dj = i0 - i1, j0 - j1
            if (di == 0 and abs(dj) == dist_adj) or (dj == 0 and abs(di) == dist_adj):
                new_cands.append((pos0, pos1))
    if len(new_cands) != 1:
        # Nothing I can do here
        return None
    pos0, pos1 = new_cands[0]
    known_positions = dict(known_positions)
    known_positions[c0] = pos0
    known_positions[adj] = pos1
    candidates = find_possible_positions(links, known_positions, target)
    if len(candidates) == 1:
        return candidates.pop()


def run_tests():
    links = get_links(get_wires_from_lines(
        """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
    ))
    assert find_center(links) ==  6
    assert find_grid(links, known_positions={1: (11, 20), 2: (10, 22), 3: (12, 20)}, target=7) == (12, 22)


def get_solutions():
    links = get_links(get_wires_from_file())
    print(find_center(links) == 551)
    print(find_grid(links, known_positions={1: (47, 30), 2: (29, 59), 3: (56, 35)}, target=2026) == (41, 53))


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
