# vi: set shiftwidth=4 tabstop=4 expandtab:
import datetime
import os


top_dir = os.path.dirname(os.path.abspath(__file__)) + "/../../"


def get_barcodes_from_lines(string):
    return [l for l in string.splitlines()]


def get_barcodes_from_file(file_path=top_dir + "resources/year2026_day4_input.txt"):
    with open(file_path) as f:
        return get_barcodes_from_lines(f.read())


def get_nb_instructions(barcode):
    for l in range(1, len(barcode) + 1):
        if all(len(set(barcode[i::l] + '?')) <= 2 for i in range(l)):
            return l
    assert False


def get_sum_nb_instructions(barcodes):
    return sum(get_nb_instructions(b) for b in barcodes)


def run_tests():
    assert get_nb_instructions("rgbrgbrgbr") == 3
    assert get_nb_instructions("?rv") == 2
    assert get_nb_instructions("o??v???y") == 5
    assert get_nb_instructions("??bg?v??") == 4
    assert get_nb_instructions("??b?????") == 1
    assert get_nb_instructions("???") == 1


def get_solutions():
    barcodes = get_barcodes_from_file()
    print(get_sum_nb_instructions(barcodes) == 7968)
    print(get_nb_instructions("".join(barcodes)) == 1978)


if __name__ == "__main__":
    begin = datetime.datetime.now()
    run_tests()
    get_solutions()
    end = datetime.datetime.now()
    print(end - begin)
