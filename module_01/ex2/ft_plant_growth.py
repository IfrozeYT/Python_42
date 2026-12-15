class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def print_infos(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.age += 1


def ft_plant_growth() -> None:
    current_day = 1
    plants = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
    ]
    initial_heights = {}
    for plant in plants:
        initial_heights[plant.name] = plant.height
    print(f"=== Day {current_day} ===")
    for plant in plants:
        plant.get_info()

    while (current_day < 7):
        for plant in plants:
            plant.grow()
            plant.age()
        current_day += 1

    print(f"=== Day {current_day} ===")
    for plant in plants:
        plant.get_info()

    print('\nGrowth this week:')
    for plant in plants:
        growth = plant.height - initial_heights[plant.name]
        print(f"{plant.name}: +{growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
