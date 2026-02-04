def water_plants(plants_list: list) -> None:
    res: int = 0
    print("Opening watering system")
    try:
        for plant in plants_list:
            if plant is None:
                raise ValueError(f"Cannot water {plant} - invalid plant!")
            print(f"Watering {plant}")
    except ValueError as e:
        print(f"Error: {e}")
        res = 1
    finally:
        print("Closing watering system (cleanup)")
        if res == 0:
            print("Watering completed successfully!")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()
    print("Testing normal watering...")
    plants_list1: list = ["tomato", "letucce", "carrots"]
    water_plants(plants_list1)
    print()
    print("Testing with error...")
    plants_list2: list = ["tomato", None]
    water_plants(plants_list2)
    print()
    print("Cleanup always happens, even with errors!")
