def find_point_builders(instructions: list[str], point: str) -> list[str]:
    result: list[str] = []
    for instruction in instructions:
        if instruction.startswith(point + " "):
            result.append(instruction)
    return result


def find_point_usage_instructions(instructions: list[str], point: str) -> list[str]:
    result: list[str] = []
    for instruction in instructions:
        if (" " + point + " " in instruction) or (instruction.endswith(" " + point)) and not instruction.startswith(point + " "):
            result.append(instruction)
    return result


def get_coords(instructions: list[str], point: str, points_called: set[str]) -> tuple[int, int] | None:
    if point in points_called:
        # to calculate 'X' we are asking for 'X'
        return None
    points_called.add(point)

    print(f"Calling get_cords with point: {point}")
    builders = find_point_builders(instructions, point)
    coords = None
    if len(builders) == 0:
        usages = find_point_usage_instructions(instructions, point)
        print(f"processing usages: {usages}")
        for usage in usages:
            built = usage.split(" ")[0]
            rest = usage.removeprefix(built + " is ")
            coords_built = get_coords(instructions, built, points_called)
            if coords_built is None:
                continue
            if rest.startswith("between"):
                point1, point2 = rest.split(" and ")
                coords_other = get_coords(instructions, point2, points_called) if point1 == point else get_coords(instructions, point1, points_called)
                if coords_other is None:
                    continue
                coords = (
                    2 * coords_built[0] - coords_other[0],
                    2 * coords_built[1] - coords_other[1]
                )
                break
            else:  # from
                deltas = rest.split(" from ")[0]
                dx, dy = map(int, deltas.split(','))
                coords = (
                    coords_built[0] - dx,
                    coords_built[1] - dy
                )
                break
    else:
        print(f"Processing builders: '{builders}'")
        for builder in builders:
            builder = builder.removeprefix(point + " is ")
            if builder.startswith("at"):
                coords = tuple(map(int, builder.removeprefix("at ").split(',')))
                break
            elif builder.startswith("between"):
                point1, point2 = builder.removeprefix("between ").split(" and ")
                coords_1 = get_coords(instructions, point1, points_called)
                coords_2 = get_coords(instructions, point2, points_called)
                if coords_1 is not None and coords_2 is not None:
                    coords = (
                        (coords_1[0] + coords_2[0]) // 2,
                        (coords_1[1] + coords_2[1]) // 2
                    )
                    break
            else:
                deltas, point0 = builder.strip().split(" from ")
                coords_0 = get_coords(instructions, point0, points_called)
                if coords_0 is not None:
                    dx, dy = map(int, deltas.split(','))
                    coords = (
                        coords_0[0] + dx,
                        coords_0[1] + dy
                    )
                    break

    points_called.remove(point)
    return coords


def main():
    instructions: list[str] = []
    with open("input") as f:
        for line in f.readlines():
            line = line.strip()
            instructions.append(line)

    coords_shovel = get_coords(instructions, "SHOVEL", set())
    print(f"{coords_shovel[0]},{coords_shovel[1]}")

    coords_x = get_coords(instructions, "X", set())
    print(f"{coords_x[0]},{coords_x[1]}")


if __name__ == "__main__":
    main()