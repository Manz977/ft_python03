#!/usr/bin/python3.10
"""Player score analytics system.

This module processes player scores from command-line arguments and provides
statistical analysis including total, average, high/low scores, and range.
"""

import sys


def ScoreAnalytics(argv) -> None:
    """Analyze player scores and display statistics.

    Args:
        argv: Command-line arguments with scores as strings.
    """
    print("== Player Score Analytics ===")
    length_list = len(argv)
    if length_list < 2:
        print(" No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")

    i = 1
    players_scores = []
    while i < length_list:
        try:
            score = int(argv[i])
            players_scores.append(score)
        except ValueError:
            print(f"Error wrong format: {argv[i]}")
        i += 1
    num_of_players = len(players_scores)
    if num_of_players:
        total_score = sum(players_scores)
        max_score = max(players_scores)
        min_score = min(players_scores)
        print(f"Scores processed: {players_scores}")
        print(f"Total players: {num_of_players}")
        print(f"Total Score: {total_score}")
        print(f"Avergae score: {total_score / num_of_players}")
        print(f"High score: {max_score}")
        print(f"Low score: {min_score}")
        print(f"Score Range: {max_score - min_score}")


if __name__ == "__main__":
    ScoreAnalytics(sys.argv)
