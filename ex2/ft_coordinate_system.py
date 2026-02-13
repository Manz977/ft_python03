#!/usr/bin/python3.10
"""Game coordinate system with 3D distance calculations.

This module demonstrates tuple unpacking, coordinate parsing, and
distance calculations in 3D space.
"""

import sys
import math


def calculate_distance(
    point1: tuple[int, int, int],
    point2: tuple[int, int, int]
) -> float:

    x1, y1, z1 = point1
    x2, y2, z2 = point2

    return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def parse_coordinate_string(coord_string: str) -> tuple | None:
    """Parse coordinate string into a tuple of integers.

    Args:
        coord_string: String in format "x,y,z".

    Returns:
        tuple | None: Tuple of (x, y, z) or None if parsing fails.
    """
    try:
        points = coord_string.split(",")
        if len(points) != 3:
            raise ValueError(f"Expected 3 coordinates, got {len(points)}")
        x = int(points[0])
        y = int(points[1])
        z = int(points[2])
        return x, y, z
    except (ValueError, IndexError) as e:
        print(f"Error parsing coordinates: {e}")
        print("Error details - Type:", type(e).__name__ + ",",
              "Args:", e.args)
        return None


def unpack_and_display(point) -> None:
    """Unpack and display coordinate components.

    Args:
        point: Tuple of (x, y, z) coordinates.
    """
    x, y, z = point
    print("\nUnpacking demonstration:")
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinate: X={x}, Y={y}, Z={z}")


def coordinate_system(arguments):
    """Main coordinate system demonstration.

    Args:
        arguments: Command-line arguments with coordinate string.
    """
    print("=== Game Coordinate System ===")
    arg_list = len(arguments)
    if arg_list < 2:
        print("Error wrong coordinates:\n"
              "Usage: python3.10 ft_coordinate_system.py "
              "\"num,num,num\"")
        return

    parsed_coordinates = parse_coordinate_string(arguments[1])
    if parsed_coordinates is None:
        return None
    p1_tuple = (0, 0, 0)
    p2_tuple = (10, 20, 5)
    print(f"\nPosition created: {p2_tuple}")
    calculated_distance = calculate_distance(p1_tuple, p2_tuple)
    print(f"Distance between {p1_tuple} and {p2_tuple}: "
          f"{calculated_distance:.2f}")

    print(f"\nParsing coordinates: \"{arguments[1]}\" ")
    print(f"Parsed position: {parsed_coordinates}")

    calculated_distance = calculate_distance(p1_tuple, parsed_coordinates)
    print(f"Distance between {p1_tuple} and {parsed_coordinates}: "
          f"{calculated_distance:.1f}")

    unpack_and_display(parsed_coordinates)


if __name__ == "__main__":
    coordinate_system(sys.argv)
