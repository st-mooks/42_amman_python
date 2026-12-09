def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        message = (f"{seed_type.capitalize()} "
                   f"seeds: {quantity} {unit} available")
    elif unit == "grams":
        message = (f"{seed_type.capitalize()} "
                   f"seeds: {quantity} {unit} total")
    elif unit == "area":
        message = (f"{seed_type.capitalize()} "
                   f"seeds: covers {quantity} square meters")
    else:
        message = "Unknown unit type"
    print(message)
