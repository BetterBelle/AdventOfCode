from collections import deque
import math

INPUT: dict = {int(line.strip().split('-')[0]): [int(item) for item in line.strip().split('-')[1].split(',')] for line in open("2026/day06.txt")}
adj_list: dict[list[int]] = {}

for light in INPUT:
    # if light is not in the adj list yet, add it and it's neighbours as the value
    if light not in adj_list:
        adj_list[light] = INPUT[light]
    # otherwise, extend its adj lights
    else:
        adj_list[light].extend(INPUT[light])

    # for every adj light
    for adj_light in INPUT[light]:
        # if it's not in the adj list yet, add it, with the actual light as it's neighbour
        if adj_light not in adj_list:
            adj_list[adj_light] = [light]
        # otherwise, append the light to its adj
        else:
            adj_list[adj_light].append(light)

# if I calculate the maximum distance to all other nodes, on each node
# the center will have the least maximum distance to all nodes

def bfs(adj_list: dict[list[int]], start_light: int, find: int = None) -> int:
    depth = {start_light: 0}
    queue = deque([start_light])

    while queue:
        current = queue.popleft()
        for next_light in adj_list[current]:
            if next_light not in depth:
                if next_light == find:
                    return depth[current] + 1
                depth[next_light] = depth[current] + 1
                queue.append(next_light)

    return max(depth.values())


def get_possible_coordinates(adj_list: list[list[int]], light_ids: list[int], light_locations: list[complex], target_id: int):
    # we can now get the manhattan distance from the target to each fixed node
    manhattan_distances = [bfs(adj_list, target_id, id) for id in light_ids]

    # for dist, id in zip(manhattan_distances, light_ids):
    #     print(f'Steps from {target_id} to {id}: {dist}')

    # we have manhattan distances
    # so we can map every possible coordinate of our actual spot based on the fixed point coordinates
    # (essentially the "circle/border" of that point with the distance)
    # then find the one which overlaps on all the fixed points
    possible_coordinates = {(id, location): [] for id, location in zip(light_ids, light_locations)}
    for id, location, distance in zip(light_ids, light_locations, manhattan_distances):
        # every complex number combination where real + imaginary = distance 
        for i in range(distance):
            diff = complex(distance - i, i)
            possible_coordinates[(id, location)].extend([location + diff, location + diff * 1j, location + diff * 1j**2, location + diff * 1j**3]) 

    target_locations = []
    # now that we have all of them, we can look through the first one and see if it's in ALL the other matches
    for possible_target_location in possible_coordinates[(light_ids[0], light_locations[0])]:
        is_in_all = True
        for i in range(1, len(light_ids)):
            if possible_target_location not in possible_coordinates[(light_ids[i], light_locations[i])]:
                is_in_all = False

        if is_in_all:
            target_locations.append(possible_target_location)

    return target_locations


def get_corner_locations(adj_list: dict[list[int]], fixed_ids: list[int], fixedid_locations: list[int]) -> dict[list[int]]:
    corners = {id: [] for id in adj_list if len(adj_list[id]) == 2}

    for corner in corners:
        corners[corner] = get_possible_coordinates(adj_list, fixed_ids, fixedid_locations, corner)

    # NOTE: corners MUST be on a straight line from each other on the cartesian plane
    # (or an exact diagonal)
    # they must also be exactly one less than the square's dimensions apart from each other (or exactly twice that on the diagonal)
    # each corner lives on a diagonal line of possible locations, this means there must be exactly one quadruplet where this property is true

    min_corner = list(corners.keys())[0]
    min_corner_size = len(corners[corner])
    square_dimensions = int(math.sqrt(len(adj_list)))
    new_possible_locations = []
    # print("BEFORE")
    # for corner in corners:
    #     print(f'{corner}: {[(int(i.real), int(i.imag)) for i in corners[corner]]}')

    while min_corner_size > 1:
        min_corner = list(corners.keys())[0]
        min_corner_size = len(corners[min_corner])
        for corner in corners:
            if len(corners[corner]) < min_corner_size:
                min_corner = corner 
                min_corner_size = len(corners[min_corner])

        for corner in corners:
            if corner != min_corner:
                new_possible_locations = []
                for possible_location in corners[corner]:
                    real_location = False
                    for location in corners[min_corner]:
                        corner_diff = possible_location - location

                        if abs(int(corner_diff.real)) == 0 or abs(int(corner_diff.real)) == square_dimensions - 1:
                            if abs(int(corner_diff.imag)) == 0 or abs(int(corner_diff.imag)) == square_dimensions - 1:
                                real_location = True

                    if real_location:
                        new_possible_locations.append(possible_location)

                corners[corner] = new_possible_locations
                        

    # print("AFTER")
    # for corner in corners:
    #     print(f'{corner}: {[(int(i.real), int(i.imag)) for i in corners[corner]]}')

    # after this, sure enough, the corners are locked down to one position each, giving us a better look at the grid

    return corners


def part2(adj_list: dict[list[int]]):
    # there is a 1 to 1 mapping of the coordinates to the graph
    # we should be able to triangulate the location of ID 2026 because we know the locations of 1, 2 and 3

    fixed_ids = [1, 2, 3]
    # fixedid_solution = 7
    fixedid_solution = 2026

    # fixedid_locations: list[complex] = [11 + 20j, 10 + 22j, 12 + 20j]
    fixedid_locations: list[complex] = [47 + 30j, 29 + 59j, 56 + 35j]

    # we can also get the distance from each fixed point to the corners
    corners = get_corner_locations(adj_list, fixed_ids, fixedid_locations)

    # we can use these points to narrow down the solution as well
    for corner in corners:
        fixed_ids.append(corner)
        fixedid_locations.append(corners[corner][0])

    # now the corners give us an even better look at the solution id's location 
    # because the fixed points can possibly (and in fact, it does with my puzzle input) give us a line of points
    # the extra four points on the square cannot give a line, because reasons(???, this is intuitively true but I'm not sure why
                                                                              # it must have to do with their positions relative to the solution ID)
    # now the possible location of the solution ID gets locked to exactly one spot, regardless of the ID
    return [(int(i.real), int(i.imag)) for i in get_possible_coordinates(adj_list, fixed_ids, fixedid_locations, fixedid_solution)][0]


# part 1
distances = {light: bfs(adj_list, light) for light in adj_list}
print(min(distances, key=distances.get))

# part 2
print(part2(adj_list))
