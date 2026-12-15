def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed = seed_type.capitalize()

    if unit == "packets":
        print(f'{seed} seeds: {quantity} packets available')
    elif unit == "grams":
        print(f'{seed} seeds: {quantity} grams total')
    elif unit == "area":
        print(f'{seed} seeds: covers {quantity} square meters')
    else:
        print('Unknown unit type')


ft_seed_inventory("tomato", 5, "packets")
ft_seed_inventory("lettuce", 10, "grams")
ft_seed_inventory("carrot", 2, "area")
ft_seed_inventory("pepper", 8, "unknown")
