#!/usr/bin/python3.10
"""Inventory management system for game items.

This module provides functionality to parse, analyze, and manage game
inventory with statistics and restock recommendations.
"""

import sys


MODERATE_THRESHOLD = 5
RESTOCK_THRESHOLD = 2


def parse_inventory(arguments: list[str]) -> dict[str, int]:
    """
    Parse command line arguments into inventory dictionary.

    Args:
        arguments: List of strings in format "item:count"

    Returns:
        Dictionary mapping item names to their counts
    """
    inventory_items = {}

    if len(arguments) < 2:
        print("Error: No inventory items provided")
        return inventory_items

    try:
        for argument in arguments[1:]:
            if ':' not in argument:
                print(f"Warning: Skipping malformed input '{argument}' "
                      "(expected format: item:count)")
                continue

            parts = argument.split(":")
            if len(parts) != 2:
                print(f"Warning: Skipping malformed input '{argument}'")
                continue

            item_name = parts[0]
            item_count = int(parts[1])
            inventory_items[item_name] = item_count

    except ValueError as e:
        print(f"Error parsing input: {e}")

    return inventory_items


def sort_items_by_count_descending(
    inventory: dict[str, int]
) -> list[tuple[str, int]]:
    """Sort inventory items by count in descending order.

    Args:
        inventory: Dictionary of items and their counts

    Returns:
        List of (item, count) tuples sorted by count descending
    """
    items_list = list(inventory.items())

    # Bubble sort implementation
    for i in range(len(items_list)):
        for j in range(len(items_list) - 1):
            if items_list[j][1] < items_list[j + 1][1]:
                items_list[j], items_list[j + 1] = \
                    items_list[j + 1], items_list[j]

    return items_list


def calculate_inventory_statistics(
    inventory: dict[str, int]
) -> tuple[str, int, str, int]:
    """Calculate most and least abundant items.

    Args:
        inventory: Dictionary of items and their counts

    Returns:
        Tuple of (most_abundant_item, max_count,
                  least_abundant_item, min_count)
    """
    if not inventory:
        return ("", 0, "", 0)

    sorted_items = sort_items_by_count_descending(inventory)
    most_abundant_item, max_count = sorted_items[0]
    least_abundant_item, min_count = sorted_items[-1]

    return (most_abundant_item, max_count, least_abundant_item, min_count)


def categorize_items(
    inventory: dict[str, int]
) -> tuple[dict[str, int], dict[str, int]]:
    """Categorize items into moderate and scarce.

    Args:
        inventory: Dictionary of items and their counts

    Returns:
        Tuple of (moderate_items, scarce_items) dictionaries
    """
    moderate = {}
    scarce = {}

    for item, count in inventory.items():
        if count >= MODERATE_THRESHOLD:
            moderate[item] = count
        else:
            scarce[item] = count

    return moderate, scarce


def identify_restock_items(inventory: dict[str, int]) -> list[str]:
    """
    Identify items that need restocking based on threshold.

    Args:
        inventory: Dictionary of items and their counts

    Returns:
        List of item names that need restocking
    """
    restock_needed = []

    for item, count in inventory.items():
        if count < RESTOCK_THRESHOLD:
            restock_needed.append(item)

    return restock_needed


def display_inventory_analysis(inventory: dict[str, int]) -> None:
    """Display complete inventory analysis.

    Shows statistics and recommendations for inventory management.

    Args:
        inventory: Dictionary of items and their counts
    """
    if not inventory:
        print("Error: Inventory is empty")
        return

    print("=== Inventory System Analysis ===")

    total_items = sum(inventory.values())
    total_unique_items = len(inventory)

    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {total_unique_items}\n")

    print("=== Current Inventory ===")
    sorted_inventory = sort_items_by_count_descending(inventory)

    for item, count in sorted_inventory:
        percentage = (count / total_items * 100)
        print(f"{item}: {count} units ({percentage:.1f}%)")

    print("\n=== Inventory Statistics ===")
    most_item, most_count, least_item, least_count = \
        calculate_inventory_statistics(inventory)
    print(f"Most abundant: {most_item} ({most_count} units)")
    print(f"Least abundant: {least_item} ({least_count} units)\n")

    print("=== Item Categories ===")
    moderate, scarce = categorize_items(inventory)
    print(f"Moderate: {moderate}")
    print(f"Scarce: {scarce}")

    print("\n=== Management Suggestions ===")
    restock_needed = identify_restock_items(inventory)
    print(f"Restock needed: {restock_needed}\n")

    print("=== Dictionary Properties Demo ===")
    keys = list(inventory.keys())
    values = list(inventory.values())

    print(f"Dictionary keys: {keys}")
    print(f"Dictionary values: {values}")

    sample_item = 'sword'
    is_present = sample_item in inventory
    print(f"Sample lookup - '{sample_item}' in inventory: {is_present}")


def main(arguments: list[str]) -> None:
    """Main entry point for inventory management system.

    Args:
        arguments: Command line arguments
    """
    inventory = parse_inventory(arguments)
    display_inventory_analysis(inventory)


if __name__ == "__main__":
    main(sys.argv)
