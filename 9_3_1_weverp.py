"""
Course Number: ENGR 13100

Description:
    Replace this line with a description of your program.

Assignment Information:
    Assignment:     9.3.1
    Author:         Paul Wever, weverp@purdue.edu
    Section:        215
    Team:           06 

"""

import math


def main():
    print("Select a tool:")
    print("1) Irrigation System Check")
    print("2) Escape Velocity Calculator")
    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        # Call the function for Irrigation System Check
        soil_moisture = float(input("Enter soil moisture (%, 0-60): "))
        forecasted_rainfall = float(input("Enter forecasted rainfall (mm, 0-50): "))
        low_pressure = bool(input("Is there low pressure? (Yes/No): ").strip().lower() == "yes")
        maintenance = bool(input("Is maintenance required? (Yes/No): ").strip().lower() == "yes")
        print()
        if maintenance:
            print("DO NOT IRRIGATE - maintenance required.")
        elif low_pressure:
            print("DO NOT IRRIGATE - low pressure condition.")
        elif forecasted_rainfall > 10:
            print("DELAY - significant rainfall expected.")
        elif soil_moisture < 20:
            print("RUN FULL")
        elif 20 < soil_moisture < 25:
            print("RUN REDUCED")
        elif soil_moisture > 25:
            print("SKIP - soil moisture is adequate.")
        print()
    elif choice == "2":
        # Call the function for Escape Velocity Calculator
        planet_density = float(input("Enter planet density (kg/m^3): "))
        planet_radius = float(input("Enter planet radius (m): "))

        planet_volume = (4/3) * math.pi * planet_radius**3
        planet_mass = planet_density * planet_volume
        escape_velocity = math.sqrt((2 * 6.67430e-11 * planet_mass / planet_radius))
        print()
        print("--Calculator Results--")
        print(f"Planet Radius: {(planet_radius/1000):.2f} km")
        print(f"Escape velocity: {escape_velocity:.2f} m/s")
        print()
    else:
        print()
        print("Invalid choice.")
        print()
        main()
if __name__ == "__main__":
    main()
