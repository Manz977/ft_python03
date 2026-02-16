#!/usr/bin/python3.10
"""
Game Analytics Dashboard Module.

This module demonstrates various Python comprehension techniques
(list, dict, and set comprehensions) through a game analytics context.
"""


def list_comprehension() -> tuple[list[str], list[int], list[str]]:
  """
  Demonstrate list comprehension with player data.

  Returns:
      tuple: A tuple containing:
          - high_score (list[str]): Names of players with scores > 2000.
          - scores_double (list[int]): All player scores doubled.
          - active_players (list[str]): Names of players with scores > 1000.
  """ 
  
  players: list[list] = [
    ["Alice", 2300],
    ["David", 1800],
    ["Nick", 2150],
    ["Thomas", 1000]  
  ]
  
  try:
    high_score: list[str] = [name for name, score in players if score > 2000]
    scores_double : list[int] = [p[1]*2 for p in players]
    active_players: list[str] = [name for name, score in players if score > 1000]
  except (IndexError, ValueError) as e:
    print(f"Error processing player data: {e}")
    return [], [], []

  return high_score, scores_double, active_players


def dict_comprehension() -> tuple[dict[str, int], dict[str, int], dict[str, int]]:
  """
  Demonstrate dictionary comprehension with player categorization.

  Categorizes players into 'high', 'mid', or 'low' based on their scores
  and counts players in each category.

  Returns:
      tuple: A tuple containing:
          - players (dict[str, int]): Player names mapped to their scores.
          - counts (dict[str, int]): Category names mapped to player counts.
          - achievements (dict[str, int]): Player names mapped to achievement counts.
  """
  players: dict[str, int] = {'alice': 2300, 'bob': 1800, 'charlie': 2150, 'philip': 1450}

  try:
    category_map: dict[str, str] = {
      name: ('high' if s > 2000 else 'mid' if 1500 <= s <= 1800 else 'low')
      for name, s in players.items()
    }
    counts: dict[str, int] = {
      cat: len([name for name, c in category_map.items() if c == cat])
      for cat in set(category_map.values())
    }
  except (TypeError, ValueError) as e:
    print(f"Error categorizing players: {e}")
    return {}, {}, {}
  
  achivements: dict[str, int] = {'alice': 5, 'bob': 3, 'charlie': 7}
  
  
  return players, counts, achivements


def set_comprehension() -> tuple[set[str], set[str], set[str]]:
  """
  Demonstrate set comprehension with game log data.

  Extracts unique values from game logs including players,
  achievements, and regions.

  Returns:
      tuple: A tuple containing:
          - unique_players (set[str]): Set of unique player names.
          - unique_achievements (set[str]): Set of unique achievement names.
          - active_regions (set[str]): Set of active game regions.
  """
  game_logs: list[dict[str, str]] = [
    {'name': 'alice', 'achievement': 'first_kill', 'region': 'north'},
    {'name': 'bob', 'achievement': 'level_10', 'region': 'east'},
    {'name': 'diana', 'achievement': 'boos_slayer', 'region': 'central'},
    {'name': 'bob', 'achievement': 'level_10', 'region': 'north'}
  ]
  
  try:
    unique_players: set[str] = {log['name'] for log in game_logs}
    unique_achievements: set[str] = {log['achievement'] for log in game_logs}
    active_regions: set[str] = {log['region'] for log in game_logs}
  except KeyError as e:
    print(f"Error: Missing key in game log: {e}")
    return set(), set(), set()
  
  return unique_players, unique_achievements, active_regions
        
        
def display() -> None:
  """
  Display the game analytics dashboard.

  Calls all comprehension functions and displays their results,
  along with a combined analysis showing total players,
  achievements, average score, and top performer.
  """
  print("=== Game Analytics Dashboard ===\n")
  
  print("=== List Comprehension Examples ===")
  h_s, s_d, a_p = list_comprehension()
  print(f"High Scores (>2000): {h_s}\n"
          f"Scores Doubled: {s_d}\n"
          f"Active players: {a_p}\n")

  print("=== Dict Comprehension Examples ===")
  p, c, a = dict_comprehension()
  print(f"Player scores: {p}\n"
        f"Score categories: {c}\n"
        f"Achievement counts: {a}\n")
  
  print("=== Set Comprehension Examples ===")
  u_p, u_a, a_r = set_comprehension()
  print(f"Unique players: {u_p}\n"
          f"Unique achievements: {u_a}\n"
          f"Active regions: {a_r}\n")

  print("=== Combined Analysis ===")
  
  try:
    total_players: int = len(p)
    
    total_unique_achievements: int = sum(a.values())
    avg_score: float = sum(p.values()) / total_players
    
    top_performer: str = max(p, key=lambda name: p[name])
    
    top_score: int = p[top_performer]
    
    top_ach: int = a.get(top_performer, 0)

    print(f"Total players: {total_players}")
    print(f"Total unique achievements: {total_unique_achievements}")
    print(f"Average score: {avg_score:.1f}")
    print(f"Top performer: {top_performer} ({top_score} points, {top_ach} achievements)")
  except ZeroDivisionError:
    print("Error: No players available to calculate average score.")
  except ValueError:
    print("Error: Cannot determine top performer from empty player data.")
  except KeyError as e:
    print(f"Error: Missing expected key in data: {e}")


if __name__ == "__main__":
  try:
    display()
  except Exception as e:
    print(f"An unexpected error occurred: {e}")