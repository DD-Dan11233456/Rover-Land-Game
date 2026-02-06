# Game Constants
gravity = 1.5
velocity = 0.0
altitude = 100.0
fuel = 50.0

print("--- MOON LANDER: MISSION CONTROL ---")
print("Goal: Land with velocity less than 3.0")
print("Command: Enter fuel amount to burn (0-10)")

while altitude > 0:
    print("-" * 30)
    print(f"Altitude: {altitude}m")
    print(f"Velocity: {velocity}m/s")
    print(f"Fuel left: {fuel}")

    # Get user input
    thrust_input = input("Burn amount: ")
    
    # Simple input validation without imports
    if thrust_input.isdigit():
        thrust = float(thrust_input)
    else:
        thrust = 0.0

    # Limit thrust by available fuel
    if thrust > fuel:
        thrust = fuel
    if thrust > 10: # Engine limit
        thrust = 10.0
        
    fuel -= thrust

    # Physics Calculation
    # velocity = velocity + gravity - thrust
    velocity = velocity + gravity - thrust
    altitude = altitude - velocity

    if altitude < 0:
        altitude = 0

# Landing Results
print("\n--- TOUCHDOWN ---")
print(f"Final Velocity: {velocity}")

if velocity <= 3.0:
    print("SUCCESS! The rover is safe. 🌕")
else:
    print("CRASH! You just made a new crater. 💥")
