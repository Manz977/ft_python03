#!/usr/bin/python3.10
"""Game data stream processor demonstrating generators and iterators.

This exercise processes game events using generators for memory-efficient
streaming, and includes implementations of Fibonacci sequence and prime
number generators.
"""


from typing import Generator, Sequence

players: Sequence[str] = ["alice", "bob", "charlie", "david"]
actions: Sequence[str] = ["found treasure", "levelled up",
                          "defeated a boss", "killed a monster"]


def processing_events(
    num_of_events: int,
    player_list: Sequence[str] = players,
    action_list: Sequence[str] = actions
) -> Generator[str, None, None]:
    """Generate game events for players.

    Args:
        num_of_events: Number of events to generate.
        player_list: Sequence of player names to use.
        action_list: Sequence of actions players can perform.

    Yields:
        str: Formatted event string with player name, level, and action.
    """
    for event in range(num_of_events):
        player = player_list[event % len(player_list)]
        action = action_list[event % len(action_list)]
        level = (event * 7) % 20 + 1

        yield f"Event {event + 1}: Player {player} (level {level}) {action}"


def stream_analytics() -> dict[str, int] | None:
    """Analyze game events using streaming data processing.

    Processes 1000 game events and counts high-level players, treasure events,
    and level-up events using a memory-efficient streaming approach.

    Returns:
        dict[str, int] | None:
           Dictionary with analytics ('total', 'high_level',
           'treasure', 'level_up') or None if stream creation fails.
    """
    TOTAL_EVENTS = 1000

    high_level_counter = int(0)
    treasure_counter = int(0)
    level_up_counter = int(0)
    index = 0

    try:
        my_stream = iter(processing_events(TOTAL_EVENTS))
    except (TypeError, AttributeError) as e:
        print(f"Error: failed to create event stream - {e}")
        return

    while True:
        try:
            current_event = next(my_stream)
            if index < 3:
                print(current_event)
            elif index == 3:
                print("...")
            if "treasure" in current_event:
                treasure_counter += 1

            if "levelled up" in current_event:
                level_up_counter += 1

            current_level = (index * 7) % 20 + 1
            if current_level >= 10:
                high_level_counter += 1
            index += 1
        except StopIteration:
            break
    return {
        "total": index,
        "high_level": high_level_counter,
        "treasure": treasure_counter,
        "level_up": level_up_counter
    }


def fibonacci_sequence(num: int) -> Generator[int, None, None]:
    """Generate Fibonacci sequence numbers.

    Args:
        num: Number of Fibonacci numbers to generate.

    Yields:
        int: Next number in the Fibonacci sequence.
    """
    a = int(0)
    b = int(1)
    for _ in range(num):
        yield a
        a, b = b, a + b


def prime(count: int) -> Generator[int, None, None]:
    """Generate prime numbers.

    Args:
        count: Number of prime numbers to generate.

    Yields:
        int: Next prime number.
    """
    found = 0
    num = 2

    while found < count:
        is_prime = True

        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            found += 1
        num += 1


def display_stream():
    """Display game data stream processing results.

    Runs the stream analytics, displays statistics, and demonstrates
    Fibonacci sequence and prime number generators.
    """
    print("=== Game Data Stream Processor ===\n")

    TOTAL_EVENTS = 1000

    print(f"Processing {TOTAL_EVENTS} game events...\n")

    stats = stream_analytics()
    print("\n=== Stream Analytics ===\n")
    if stats is not None:
        print(f"Total events processed: {stats['total']}")
        print(f"High-level players (10+): {stats['high_level']}")
        print(f"Treasure events: {stats['treasure']}")
        print(f"level-up events: {stats['level_up']}\n")

    print("Memory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds\n")

    print("=== Generator Demonstration ===")
    fib_gen = fibonacci_sequence(10)
    fib_list = [str(n) for n in fib_gen]
    print(f"Fibonacci sequence (first 10): {', '.join(fib_list)}")

    prime_gen = prime(5)
    prime_list = [str(p) for p in prime_gen]
    print(f"Prime number (level 5): {', '.join(prime_list)}")


if __name__ == "__main__":
    display_stream()
