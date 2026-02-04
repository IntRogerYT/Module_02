class PlantError(Exception):
    pass


class InvalidNameError(PlantError):
    pass


class BadWaterLevelError(PlantError):
    pass


class UnreasonableSunlightError(PlantError):
    pass


def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> None:
    try:
        if plant_name == "":
            raise InvalidNameError("Plant name cannot be empty!")
        elif water_level < 1:
            raise BadWaterLevelError(f"Water level {water_level} is too low"
                                     " (min 1)")
        elif water_level > 10:
            raise BadWaterLevelError(f"Water level {water_level} is too high"
                                     " (max 10)")
        elif sunlight_hours < 2:
            raise UnreasonableSunlightError(f"Sunlight hours {sunlight_hours}"
                                            " is too low (min 2)")
        elif sunlight_hours > 12:
            raise UnreasonableSunlightError(f"Sunlight hours {sunlight_hours}"
                                            " is too high (max 12)")
        else:
            print(f"Plant '{plant_name}' is healthy!")
    except PlantError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("=== Garden Plant Health Checker ===")
    print()
    print("Testing good values...")
    check_plant_health("tomato", 9, 10)
    print()
    print("Testing empty plant name...")
    check_plant_health("", 9, 10)
    print()
    print("Testing bad water level...")
    check_plant_health("tomato", 15, 10)
    print()
    print("Testing bad sunlight hours...")
    check_plant_health("tomato", 9, 0)
    print()
    print("All error raising tests completed!")
