import random


ALL_ACHIEVEMENTS = [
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


ALL_ACHIEVEMENTS_LEN = len(ALL_ACHIEVEMENTS)


def gen_player_achievements(min_count: int = 1,
                            max_count: int = ALL_ACHIEVEMENTS_LEN) -> set[str]:
    if max_count > ALL_ACHIEVEMENTS_LEN:
        max_count = ALL_ACHIEVEMENTS_LEN
    if max_count < 1:
        max_count = 1
    if min_count > max_count:
        min_count = max_count
    if min_count < 1:
        min_count = 1
    count = random.randint(min_count, max_count)
    return set(random.sample(ALL_ACHIEVEMENTS, count))


def gen_player(name: str) -> tuple[str, set[str]]:
    player = (
        name,
        gen_player_achievements(),
    )
    return player


def print_unique_achievements(player: tuple[str, set[str]],
                              players: list[tuple[str, set[str]]]) -> None:
    players = players.copy()
    players.remove(player)
    name, unique_achievements = player
    for other_player in players:
        unique_achievements = unique_achievements.difference(
            other_player[1])
    print(f"Only {name} has: {unique_achievements}")


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    alice = gen_player("Alice")
    bob = gen_player("Bob")
    charlie = gen_player("Charlie")
    dylan = gen_player("Dylan")
    all_distinct = alice[1].union(
        bob[1],
        charlie[1],
        dylan[1]
    )
    players = [alice, bob, charlie, dylan]
    for player in players:
        name, achievements = player
        print(f"Player {name}: {achievements}")
    print(f"\nAll distinct achievements: {all_distinct}\n")
    common = alice[1]
    for player in players[1:]:
        common = common.intersection(player[1])
    print(f"Common achievements: {common}\n")
    for player in players:
        print_unique_achievements(player, players)
    print()
    all_achievements_set = set(ALL_ACHIEVEMENTS)
    for player in players:
        name, achievements = player
        missing = all_achievements_set.difference(achievements)
        print(f"{name} is missing: {missing}")
