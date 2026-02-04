class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class InvalidNameError(PlantError):
    pass


class BadWaterLevelError(PlantError):
    pass


class UnreasonableSunlightError(PlantError):
    pass


class GardenManager:
    def __init__(self, name: str) -> None:
        self.name: str = name
        self.plants: list[str] = []

    def add_plant(self, name: str) -> None:
        try:
            if name is None or name == "":
                raise InvalidNameError("Plant name cannot be empty!")
            self.plants.append(name)
            print(f"Added {name} succesfully")
        except InvalidNameError as e:
            print(f"Error adding plant: {e}")

    def water_plants(self, plants_list: list[str]) -> None:
        print("Opening watering system")
        try:
            for plant in plants_list:
                if plant is None:
                    raise ValueError(f"Cannot water {plant} - invalid plant!")
                print(f"Watering {plant} - success")
        except ValueError as e:
            print(f"Error: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self, plant_name: str, water_level: int,
                           sunlight_hours: int) -> None:
        try:
            if plant_name == "":
                raise InvalidNameError("Plant name cannot be empty!")
            elif water_level < 1:
                raise BadWaterLevelError(f"Water level {water_level} is too "
                                         "low (min 1)")
            elif water_level > 10:
                raise BadWaterLevelError(f"Water level {water_level} is too "
                                         "high (max 10)")
            elif sunlight_hours < 2:
                raise UnreasonableSunlightError(f"Sunlight hours"
                                                f" {sunlight_hours}"
                                                " is too low (min 2)")
            elif sunlight_hours > 12:
                raise UnreasonableSunlightError(f"Sunlight hours "
                                                f"{sunlight_hours}"
                                                " is too high (max 12)")
            else:
                print(f"{plant_name}: healthy (water: {water_level}, sun: "
                      f"{sunlight_hours})")
        except PlantError as e:
            print(f"Error checking {plant_name}: {e}")

    def error_recovery(self, error: str) -> None:
        print("Testing error recovery...")
        try:
            raise GardenError(error)
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        finally:
            print("System recovered and continuing...")


if __name__ == "__main__":
    print("=== Garden Management System ===")
    print()
    bob = GardenManager("Bob")
    bob.add_plant("tomato")
    bob.add_plant("lettuce")
    bob.add_plant("")
    print()
    bob.water_plants(bob.plants)
    print()
    print("Checking plant health...")
    bob.check_plant_health(bob.plants[0], 5, 8)
    bob.check_plant_health(bob.plants[1], 15, 8)
    print()
    bob.error_recovery("Not enough water in tank")
    print()
    print("Garden management system test complete!")
