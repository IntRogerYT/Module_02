class GardenError(Exception):
    """Basic Error for garden problems"""
    pass


class PlantError(GardenError):
    """Error for problems with plants (inherits from GardenError)"""
    pass


class WaterError(GardenError):
    """Error for problems with watering (inherits from GardenError)"""
    pass


def custom_garden_errors_demo() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as e:
        print(f"caught PlantError: {e}")
    print()
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print(f"caught WaterError: {e}")
    print()
    print("Testing catching all garden errors...")
    errors_a_provar = [
        PlantError("The tomato plant is wilting!"),
        WaterError("Not enough water in the tank!")
    ]
    for error in errors_a_provar:
        try:
            raise error
        except GardenError as e:
            print(f"Caught a garden error: {e}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    custom_garden_errors_demo()
