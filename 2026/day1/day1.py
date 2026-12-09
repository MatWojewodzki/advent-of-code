def main():
    id_occurence_count: dict[int, int] = dict()

    with open("input") as f:
        for line in f.readlines():
            number = int(line)
            if number in id_occurence_count.keys():
                id_occurence_count[number] += 1
            else:
                id_occurence_count[number] = 1

    tuple_list = [(count, container_id) for container_id, count in id_occurence_count.items()]
    tuple_list.sort()
    product = 1
    for i in range(-1, -4, -1):
        product *= tuple_list[i][1]
    print(product)

    product = 1
    for i in range(3):
        product *= tuple_list[i][1]
    print(product)


if __name__ == "__main__":
    main()
