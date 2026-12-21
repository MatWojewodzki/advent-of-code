from math import sqrt


type Conns = dict[int, list[int]]
type Point = tuple[int, int]


COORDS_1 = (47, 30)
COORDS_2 = (29, 59)


def parse_conns() -> Conns:
    conns: Conns = dict()
    with open("input") as f:
        for line in f.readlines():
            line = line.strip()
            first, others = line.split('-')
            first = int(first)
            others = map(int, others.split(','))
            if first not in conns.keys():
                conns[first] = []

            for other in others:
                conns[first].append(other)
                if other not in conns.keys():
                    conns[other] = [first]
                else:
                    conns[other].append(first)
    return conns


def degree(conns: Conns, node: int) -> int:
    return len(conns[node])

def get_edge_neighbour(conns: Conns, node: int, prev_edge: int) -> int:
    next_edge = -1
    for neighbour in conns[node]:
        if neighbour != prev_edge and degree(conns, neighbour) < 4:
            next_edge = neighbour
    return next_edge

def find_common_neighbour(conns: Conns, node1: int, node2: int, prev_common: int) -> int:
    next_common = -1
    for neighbour in conns[node1]:
        if neighbour != prev_common and neighbour in conns[node2]:
            next_common = neighbour
    return next_common


def main():
    conns = parse_conns()
    square_length = int(sqrt(len(conns)))

    corner = -1
    for light, wires in conns.items():
        if len(wires) == 2:
            corner = light
            break

    prev_diagonal = [corner]
    diagonal = conns[corner]
    diagonal_number = 1
    coords_2026_local: Point | None = (0, 0) if corner == 2026 else (0, 1) if diagonal[0] == 2026 else (1, 0) if diagonal[1] == 2026 else None
    coords_1_local: Point | None = (0, 0) if corner == 1 else (0, 1) if diagonal[0] == 1 else (1, 0) if diagonal[1] == 1 else None
    coords_2_local: Point | None = (0, 0) if corner == 2 else (0, 1) if diagonal[0] == 2 else (1, 0) if diagonal[1] == 2 else None
    while diagonal_number + 1 < square_length or coords_2026_local is None or coords_1_local is None or coords_2_local is None:
        if diagonal_number + 1 < square_length:
            new_diagonal = [-1 for _ in range(len(diagonal) + 1)]

            new_diagonal[0] = get_edge_neighbour(conns, diagonal[0], prev_diagonal[0])
            coords = (0, diagonal_number + 1)
            if new_diagonal[0] == 2026:
                coords_2026_local = coords
            elif new_diagonal[0] == 1:
                coords_1_local = coords
            elif new_diagonal[0] == 2:
                coords_2_local = coords

            new_diagonal[-1] = get_edge_neighbour(conns, diagonal[-1], prev_diagonal[-1])
            coords = (diagonal_number + 1, 0)
            if new_diagonal[-1] == 2026:
                coords_2026_local = coords
            elif new_diagonal[-1] == 1:
                coords_1_local = coords
            elif new_diagonal[-1] == 2:
                coords_2_local = coords

            for i in range(len(diagonal) - 1):
                new_diagonal[i + 1] = find_common_neighbour(conns, diagonal[i], diagonal[i + 1], prev_diagonal[i])
                coords = (i + 1, diagonal_number - i)
                if new_diagonal[i + 1] == 2026:
                    coords_2026_local = coords
                elif new_diagonal[i + 1] == 1:
                    coords_1_local = coords
                elif new_diagonal[i + 1] == 2:
                    coords_2_local = coords

            prev_diagonal = diagonal
            diagonal = new_diagonal
        else:
            new_diagonal = [-1 for _ in range(len(diagonal) - 1)]

            for i in range(len(diagonal) - 1):
                new_diagonal[i] = find_common_neighbour(conns, diagonal[i], diagonal[i + 1], prev_diagonal[i if len(diagonal) == square_length else i + 1])
                coords = (square_length - len(new_diagonal) + i, square_length - 1 - i)
                if new_diagonal[i] == 2026:
                    coords_2026_local = coords
                elif new_diagonal[i] == 1:
                    coords_1_local = coords
                elif new_diagonal[i] == 2:
                    coords_2_local = coords

            prev_diagonal = diagonal
            diagonal = new_diagonal

        diagonal_number += 1

        if len(diagonal) == square_length:
            print(diagonal[square_length // 2])

    coords_2026 = (
        COORDS_1[0] + (coords_2026_local[0] - coords_1_local[0]) * int((coords_2_local[0] - coords_1_local[0]) / (COORDS_2[0] - COORDS_1[0])),
        COORDS_1[1] + (coords_2026_local[1] - coords_1_local[1]) * int((coords_2_local[1] - coords_1_local[1]) / (COORDS_2[1] - COORDS_1[1]))
    )
    print(f"{coords_2026[0]},{coords_2026[1]}")


if __name__ == "__main__":
    main()
