import random


def gen_player_achievements(min_count: int = 1,
                            max_count: int = 2) -> set[str]:
    all_achievements = [
        "Big Stick Energy",
        "Master Baiter",
        "Hard Mode Enthusiast",
        "Size Doesn't Matter, DPS Does",
        "Unsolicited Sword Pic",
        "The Art of Getting Wood",
        "Certified Chest Inspector",
        "Always Comes Prepared",
        "Taking It Like a Tank",
        "Fifty Shades of Grind",
        "One Night Raid",
        "All Thrust, No Parry",
        "All Loot, No Booty",
        "A Very Disappointing Encounter",
        "Multiple Criticals",
    ]
    achievements_len = all_achievements.__len__() - 1
    count = random.randint(min_count, max_count)
    achievements = set(
        [
            all_achievements[random.randint(1, achievements_len)]
            for i in range(count)
        ]
    )
    return achievements


def gen_player(name: str) -> dict:
    player = {
        "name": name,
        "achievements": gen_player_achievements(),
    }
    return player


def print_unique_achievements(player: dict, players: list[dict]) -> None:
    players = list(players)
    players.remove(player)
    unique_achievements = player['achievements']
    for other_player in players:
        unique_achievements = unique_achievements.difference(
            other_player['achievements'])
    print(f"Only {player['name']} has: {unique_achievements}")


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    alice = gen_player("Alice")
    bob = gen_player("Bob")
    charlie = gen_player("Charlie")
    dylan = gen_player("Dylan")
    all_distinct = alice['achievements'].union(
        bob['achievements']
        ).union(
        charlie['achievements']
        ).union(
        dylan['achievements']
    )
    players = [alice, bob, charlie, dylan]
    for player in players:
        print(f"Player {player['name']}: {player['achievements']}")
    print(f"\nAll distinct achievements: {all_distinct}\n")
    common = alice["achievements"]
    for player in players[1:]:
        common = common.intersection(player["achievements"])
    print(f"Common achievements: {common}\n")
    for player in players:
        print_unique_achievements(player, players)
    print()
    for player in players:
        all_others = all_distinct.difference(player['achievements'])
        print(f"{player['name']} is missing: {all_others}")
