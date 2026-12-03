with open("./input.txt") as f:
    ids = {}
    result = 0
    for line in f:
        line = line.strip()
        if line in ids:
            ids[line] = ids[line] + 1
        else:
            ids[line] = 1

    sorted_ids = []
    for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=True):
        sorted_ids.append(int(k))

    result = sorted_ids[0] * sorted_ids[1] * sorted_ids[2]
    print(result)
