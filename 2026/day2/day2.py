def main():
    waypoints = "roygbv"
    with open("input") as f:
        code = f.read().strip()

    distance = 0
    current_waypoint = 'r'
    for waypoint in code:
        idx_start = waypoints.index(current_waypoint)
        idx_stop = waypoints.index(waypoint)
        if idx_stop == idx_start:
            distance += len(waypoints)
        else:
            distance += (idx_stop - idx_start) % len(waypoints)
        current_waypoint = waypoint
    print(distance)
    
    max_distance = len(waypoints) * code.count('r')
    prev_waypoint = 'r'
    for waypoint in reversed(waypoints[1:]):
        if code.count(waypoint) > 0:
            max_distance += (waypoints.index(waypoint) - waypoints.index(prev_waypoint)) % len(waypoints)
            max_distance += len(waypoints) * (code.count(waypoint) - 1)
            prev_waypoint = waypoint
    print(max_distance)


if __name__ == "__main__":
    main()
