#!/usr/bin/python3.10
"""Command Quest - Display command-line arguments.

This exercise demonstrates basic command-line argument handling and parsing.
"""

import sys


def CommandQuest(arguments) -> None:
    """Display information about command-line arguments.

    Args:
        arguments: List of command-line arguments from sys.argv.

    Raises:
        ValueError: When no arguments are provided (only program name).
    """
    try:
        print("=== Command Quest ===")
        if len(arguments) < 2:
            raise ValueError(f"\nProgram name: {arguments[0]}\n"
                             f"Total arguments: {len(arguments)}")

        print(f"Program Name: {arguments[0]}")
        print(f"Argument received: {len(arguments) - 1}")

        i = int(1)
        while i < len(arguments):
            print(f"Argument {i}: {arguments[i]}")
            i += 1
        print(f"Total arguments: {len(arguments)}")
    except ValueError as e:
        print(f"No arguments provided! {e}")


if __name__ == "__main__":
    CommandQuest(sys.argv)
