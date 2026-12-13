def get_number(prompt):
    """Read a valid numeric value from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_positive_number(prompt):
    """Read a number that must be greater than zero."""
    while True:
        value = get_number(prompt)
        if value > 0:
            return value
        print("Value must be greater than zero.")


def force():
    mass = get_number("Mass (kg): ")
    acceleration = get_number("Acceleration (m/s^2): ")
    print(f"Force = {mass * acceleration:.4g} N")


def weight():
    mass = get_number("Mass (kg): ")
    print(f"Weight = {mass * 9.81:.4g} N")


def work():
    force_value = get_number("Force (N): ")
    distance = get_number("Displacement (m): ")
    print(f"Work = {force_value * distance:.4g} J")
    print("Assumption: force and displacement act in the same direction.")


def average_velocity():
    distance = get_number("Displacement (m): ")
    time = get_positive_number("Time (s): ")
    print(f"Average velocity = {distance / time:.4g} m/s")


def acceleration():
    final_velocity = get_number("Final velocity (m/s): ")
    initial_velocity = get_number("Initial velocity (m/s): ")
    time = get_positive_number("Time (s): ")
    print(f"Acceleration = {(final_velocity - initial_velocity) / time:.4g} m/s^2")


def power():
    work_done = get_number("Work done (J): ")
    time = get_positive_number("Time (s): ")
    print(f"Power = {work_done / time:.4g} W")


def pressure():
    force_value = get_number("Force (N): ")
    area = get_positive_number("Area (m^2): ")
    print(f"Pressure = {force_value / area:.4g} Pa")


def density():
    mass = get_number("Mass (kg): ")
    volume = get_positive_number("Volume (m^3): ")
    print(f"Density = {mass / volume:.4g} kg/m^3")


def momentum():
    mass = get_number("Mass (kg): ")
    velocity = get_number("Velocity (m/s): ")
    print(f"Momentum = {mass * velocity:.4g} kg m/s")


def kinetic_energy():
    mass = get_number("Mass (kg): ")
    velocity = get_number("Velocity (m/s): ")
    print(f"Kinetic energy = {0.5 * mass * velocity ** 2:.4g} J")


CALCULATIONS = {
    "1": ("Force (F = ma)", force),
    "2": ("Weight (W = mg)", weight),
    "3": ("Work (Work = Fd)", work),
    "4": ("Average velocity (v = d/t)", average_velocity),
    "5": ("Acceleration (a = (v-u)/t)", acceleration),
    "6": ("Power (P = Work/t)", power),
    "7": ("Pressure (p = F/A)", pressure),
    "8": ("Density (rho = m/V)", density),
    "9": ("Momentum (p = mv)", momentum),
    "10": ("Kinetic energy (KE = 0.5mv^2)", kinetic_energy),
}


def engineering_menu():
    while True:
        print("\nENGINEERING CALCULATIONS")
        for key, (label, _) in CALCULATIONS.items():
            print(f"{key}. {label}")
        print("0. Return to main menu")

        choice = input("Choose a calculation: ").strip()
        if choice == "0":
            return
        if choice in CALCULATIONS:
            print()
            CALCULATIONS[choice][1]()
        else:
            print("Invalid selection.")


LENGTH_TO_METRES = {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000}
MASS_TO_KG = {"mg": 0.000001, "g": 0.001, "kg": 1, "t": 1000}
TIME_TO_SECONDS = {"s": 1, "min": 60, "h": 3600}
FORCE_TO_NEWTONS = {"N": 1, "kN": 1000}
PRESSURE_TO_PASCALS = {"Pa": 1, "kPa": 1000, "MPa": 1000000}
ENERGY_TO_JOULES = {"J": 1, "kJ": 1000}
SPEED_TO_MPS = {"m/s": 1, "km/h": 1 / 3.6}
AREA_TO_M2 = {"mm2": 0.000001, "cm2": 0.0001, "m2": 1}
VOLUME_TO_M3 = {"cm3": 0.000001, "L": 0.001, "m3": 1}

CONVERTERS = {
    "1": ("Length", LENGTH_TO_METRES),
    "2": ("Mass", MASS_TO_KG),
    "3": ("Time", TIME_TO_SECONDS),
    "4": ("Force", FORCE_TO_NEWTONS),
    "5": ("Pressure", PRESSURE_TO_PASCALS),
    "6": ("Energy", ENERGY_TO_JOULES),
    "7": ("Speed", SPEED_TO_MPS),
    "8": ("Area", AREA_TO_M2),
    "9": ("Volume", VOLUME_TO_M3),
}


def convert_units():
    while True:
        print("\nUNIT CONVERSIONS")
        for key, (label, units) in CONVERTERS.items():
            print(f"{key}. {label} ({', '.join(units.keys())})")
        print("0. Return to main menu")

        choice = input("Choose a quantity: ").strip()
        if choice == "0":
            return
        if choice not in CONVERTERS:
            print("Invalid selection.")
            continue

        label, units = CONVERTERS[choice]
        value = get_number("Enter value in the starting unit: ")
        from_unit = input(f"Starting unit ({', '.join(units.keys())}): ").strip()
        to_unit = input(f"Target unit ({', '.join(units.keys())}): ").strip()

        if from_unit not in units or to_unit not in units:
            print("Invalid unit. Check the available units and try again.")
            continue

        converted = value * units[from_unit] / units[to_unit]
        print(f"{value:g} {from_unit} = {converted:.6g} {to_unit}")


def main_menu():
    while True:
        print("\n" + "=" * 45)
        print("        BASIC ENGINEERING CALCULATOR")
        print("=" * 45)
        print("1. Engineering calculations")
        print("2. SI unit conversions")
        print("0. Exit")

        choice = input("Select an option: ").strip()
        if choice == "1":
            engineering_menu()
        elif choice == "2":
            convert_units()
        elif choice == "0":
            print("Thank you for using the Engineering Calculator.")
            break
        else:
            print("Invalid selection. Please choose 1, 2, or 0.")


if __name__ == "__main__":
    main_menu()
