# Each factor = how many base units (metre / kilogram) make 1 of that unit
length = {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
          "inch": 0.0254, "foot": 0.3048, "mile": 1609.344}
weight = {"mg": 0.000001, "g": 0.001, "kg": 1, "tonne": 1000,
          "ounce": 0.0283495, "pound": 0.453592}
temperature = ["c", "f", "k"]           # Celsius, Fahrenheit, Kelvin

names = ["", "Length", "Weight", "Temperature"]

while True:
    print()
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Exit")
    choice = input("Choose (1-4): ").strip()

    if choice == "4":
        print("Goodbye!")
        break
    if choice != "1" and choice != "2" and choice != "3":
        print("Invalid choice. Enter 1, 2, 3 or 4.")
        continue

    # Pick the units for the chosen category
    if choice == "1":
        units = list(length.keys())
    elif choice == "2":
        units = list(weight.keys())
    else:
        units = temperature
    print()
    print(names[int(choice)], "units:", units)

    # Ask for the 'from' unit until it is valid
    while True:
        from_unit = input("Convert from: ").strip().lower()
        if from_unit in units:
            break
        print("Unknown unit. Choose from", units)

    # Ask for the 'to' unit until it is valid
    while True:
        to_unit = input("Convert to: ").strip().lower()
        if to_unit in units:
            break
        print("Unknown unit. Choose from", units)

    # Ask for the number until it is valid
    while True:
        text = input("Enter value: ").strip()

        body = text                     # remove a leading minus sign
        if len(text) > 0 and text[0] == "-":
            body = text[1:]

        ok = True
        dots = 0
        digits = 0
        for ch in body:                 # check every character
            if ch == ".":
                dots = dots + 1
            elif ch in "0123456789":
                digits = digits + 1
            else:
                ok = False
        if dots > 1 or digits == 0:
            ok = False

        if not ok:
            print("Invalid number. Use digits only, e.g. 12 or -3.5")
            continue

        value = float(text)

        # Extra checks for impossible values
        if choice != "3" and value < 0:
            print("Length and weight cannot be negative.")
            continue
        if choice == "3":
            if from_unit == "c":
                celsius = value
            elif from_unit == "f":
                celsius = (value - 32) * 5 / 9
            else:
                celsius = value - 273.15
            if celsius < -273.15:
                print("Below absolute zero is not possible.")
                continue
        break                           # value is fine

    # Do the conversion
    if choice == "1":
        result = value * length[from_unit] / length[to_unit]
    elif choice == "2":
        result = value * weight[from_unit] / weight[to_unit]
    else:
        if to_unit == "c":
            result = celsius
        elif to_unit == "f":
            result = celsius * 9 / 5 + 32
        else:
            result = celsius + 273.15

    print()
    print(value, from_unit, "=", round(result, 4), to_unit)