#!/usr/bin/python3.10

import sys


def CommandQuest(arguments) -> None:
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
