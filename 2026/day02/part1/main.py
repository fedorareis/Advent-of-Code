with open("./input.txt") as f:
    waypoints = "roygbv"
    waypoints_length = len(waypoints)
    current_way = "r"
    current_pos = 0
    result = 0
    for line in f:
        line = line.strip()
        for char in line:
            if char == current_way:
                result = result + waypoints_length
                continue
            new_pos = waypoints.find(char)
            if new_pos < current_pos:
                result = result + (waypoints_length - (current_pos - new_pos))
            else:
                result = result + (new_pos - current_pos)
            current_pos = new_pos
            current_way = char

    print(result)
