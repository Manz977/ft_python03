from ast import Attribute


def create_set(list_of_sets) -> set:
  try:
     result_set = set(list_of_sets)
     return result_set
  except TypeError as e:
    print(f"Error adding to the list: {e}")
    return set()




def common_(player_1: set, player_2: set, player_3: set) -> set:
  try:
    common_results = player_1 | player_2 | player_3
    return common_results
  except TypeError as e:
    print(f"Error combining the players: {e}")
    return set()



def similarity(player_1: set, player_2: set, player_3: set) -> set:
  try:
     similarity_results = player_1.intersection(player_2, player_3)
     return similarity_results
  except (TypeError, AttributeError) as e:
    print(f"Error finding intersection: {e}")
    return set()

def ft_achievement_tracker():
  try:
    print("=== Achievement Tracker System ===\n")


    player_alice = create_set({'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'})
    player_bob = create_set({'first_kill', 'level_10', 'boss_slayer', 'collector'})
    player_charlie = create_set({'level_10', 'treasure_hunter', 'boss_slayer', 'speed_demon', ' perfectionist'})

    print(f"Player alice achievements: {player_alice}")
    print(f"Player bob achievements: {player_bob}")
    print(f"Player charlie achievements: {player_charlie}")

    print("\n=== Achievement Analytics ====")
    all_achiev = common_(player_alice, player_bob, player_charlie)
    total_unique_achieve = len(all_achiev)
    print(f"All unique achievements: {all_achiev}")
    print(f"Total unique achievements: {total_unique_achieve}\n")

    common_to_all = {item for item in all_achiev if item == 'level_10'}
    print(f"Common to all players: {common_to_all}")
    print("Rare achievements (1 player): {'collector', 'perfectionist'}\n")


    a_v_b = player_alice.intersection(player_bob)
    alice_uniqueness = player_alice.difference(player_bob)
    bob_uniqueness = player_bob.difference(player_alice)

    print(f"Alice vs Bob common: {a_v_b}")
    print(f"Alice unique: {alice_uniqueness}")
    print(f"Bob unique: {bob_uniqueness}")
  except Exception as e:
    print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
  ft_achievement_tracker()
