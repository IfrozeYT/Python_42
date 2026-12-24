class GardenError(Exception):
    """Base exception for all garden-related errors."""

    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    """Exception raised for plant-related errors."""

    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    """Exception raised for watering-related errors."""

    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def trigger_plant_error() -> None:
    """Raise a PlantError."""
    raise PlantError("The tomato plant is wilting!")


def trigger_water_error() -> None:
    """Raise a WaterError."""
    raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    """Test raising and catching custom garden exceptions."""
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")
    try:
        trigger_plant_error()
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print("\nTesting WaterError...")
    try:
        trigger_water_error()
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("\nTesting catching all garden errors...")
    for func in (trigger_plant_error, trigger_water_error):
        try:
            func()
        except GardenError as e:
            print(f"Caught a garden error: {e}")

    print("\nAll custom error types tested successfully!")


if __name__ == "__main__":
    test_custom_errors()
