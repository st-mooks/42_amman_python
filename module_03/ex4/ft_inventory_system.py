from sys import argv


def parse_input(argv: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in argv:
        try:
            key, value = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if key in inventory.keys():
            print(f"Redundant item '{key}' - discarded")
        else:
            try:
                inventory[key] = int(value)
            except ValueError as e:
                print(f"Quantity error for '{key}': {e}")
    return inventory


def find_most_least(
        inventory: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
    most_item = ""
    most_qty = -2147483648
    least_item = ""
    least_qty = 2147483647
    for key, value in inventory.items():
        if value > most_qty:
            most_qty = value
            most_item = key
        if value < least_qty:
            least_qty = value
            least_item = key
    return {most_item: most_qty}, {least_item: least_qty}


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    argv = argv[1:]
    inventory = parse_input(argv)
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total_qty = sum(inventory.values())
    print(f"Total quantity of the {len(inventory.keys())} items: {total_qty}")
    for item in inventory.keys():
        print(f"Item {item} represents",
              f"{round(float(inventory[item] / total_qty) * 100, 1)}%")
    most, least = find_most_least(inventory)
    key, value = list(most.items())[0]
    print(f"Item most abundant: {key} with quantity {value}")
    key, value = list(least.items())[0]
    print(f"Item least abundant: {key} with quantity {value}")
    inventory.update([('magic_item', 1)])
    print(f"Updated inventory: {inventory}")
