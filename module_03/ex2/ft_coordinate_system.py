import math


def get_distance(pos1: tuple[float, ...], pos2: tuple[float, ...]) -> float:
    distance = math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2 +
                         (pos1[2] - pos2[2])**2)
    return distance


def get_player_pos() -> tuple[float, ...]:
    while True:
        try:
            coords = input("Enter new coordinates as floats "
                           "in format 'x,y,z': ").split(',')
            if coords.__len__() != 3:
                print("Invalid syntax")
                continue
            x = float(coords[0])
            y = float(coords[1])
            z = float(coords[2])
            break
        except ValueError as e:
            print(f"Error on parameter {e.__str__().split(': ')[-1]}: {e}")
    return tuple([x, y, z])


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    distance = get_distance(pos1, tuple([0, 0, 0]))
    print(f"Distance to centre: {round(distance, 4)}\n")
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    distance = get_distance(pos1, pos2)
    print(f"Distance between the 2 sets of coordinates: {round(distance, 4)}")
