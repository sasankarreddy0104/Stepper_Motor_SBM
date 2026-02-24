from gpiozero import OutputDevice
from time import sleep

# GPIO pins
STEP = OutputDevice(17)
DIR  = OutputDevice(27)
ENA  = OutputDevice(22)

# Acceleration tuning
PULSE_HIGH = 0.002
START_DELAY = 0.05
END_DELAY = 0.004
RAMP_STEPS = 300

def enable_driver():
    ENA.on()   # If your driver uses ENA.on() to enable, flip this

def step_once(delay):
    STEP.on()
    sleep(PULSE_HIGH)
    STEP.off()
    sleep(delay - PULSE_HIGH)

def move_steps(steps, direction):
    DIR.value = bool(direction)
    enable_driver()

    for i in range(steps):
        if i < RAMP_STEPS:
            delay = START_DELAY - (i / RAMP_STEPS) * (START_DELAY - END_DELAY)
        else:
            delay = END_DELAY

        step_once(delay)

# ===========================
# MAIN LOOP (INTERACTIVE)
# ===========================
while True:
    try:
        print("\n--- Stepper Control ---")
        steps = int(input("Enter number of steps (0 to exit): "))
        if steps == 0:
            print("Exiting.")
            break
        
        direction = int(input("Enter direction (1=forward, 0=backward): "))
        if direction not in [0, 1]:
            print("Invalid direction. Use 0 or 1.")
            continue
        
        print(f"Moving {steps} steps, direction {direction}...")
        move_steps(steps, direction)
        print("Done. Holding position.")

    except KeyboardInterrupt:
        print("\nStopped by user.")
        break

    except ValueError:
        print("Please enter valid numbers.")