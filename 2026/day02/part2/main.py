with open("./input.txt") as f:
    waypoints = "roygbv"
    waypoints_length = len(waypoints)
    current_way = "r"
    current_pos = 0
    inst_map = {
        "r": 0,
        "v": 0,
        "b": 0,
        "g": 0,
        "y": 0,
        "o": 0,
    }
    result = 0
    for line in f:
        line = line.strip()
        for char in line:
            inst_map[char] = inst_map[char] + 1

    for k, v in inst_map.items():
        while v > 0:
            v = v - 1
            if k == current_way:
                result = result + waypoints_length
                continue
            new_pos = waypoints.find(k)
            if new_pos < current_pos:
                result = result + (waypoints_length - (current_pos - new_pos))
            else:
                result = result + (new_pos - current_pos)
            current_pos = new_pos
            current_way = k

    print(result)
