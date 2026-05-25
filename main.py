import RPi.GPIO as GPIO
import time

# --- PIN CONFIGURATION ---
# Ultrasonic Sensor Pins
PIN_TRIGGER = 23
PIN_ECHO = 24

# Traffic Light Pins
PIN_RED = 17
PIN_YELLOW = 27
PIN_GREEN = 22

# --- SETUP ---
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Configure Ultrasonic Pins
GPIO.setup(PIN_TRIGGER, GPIO.OUT)
GPIO.setup(PIN_ECHO, GPIO.IN)

# Configure LED Pins
GPIO.setup(PIN_RED, GPIO.OUT)
GPIO.setup(PIN_YELLOW, GPIO.OUT)
GPIO.setup(PIN_GREEN, GPIO.OUT)


def set_lights(red, yellow, green):
    """Helper function to easily turn the LEDs on (True) or off (False)"""
    GPIO.output(PIN_RED, red)
    GPIO.output(PIN_YELLOW, yellow)
    GPIO.output(PIN_GREEN, green)


def get_distance():
    """Measures the distance using the ultrasonic sensor in cm"""
    # Ensure trigger is low initially
    GPIO.output(PIN_TRIGGER, False)
    time.sleep(0.1)

    # Send a 10 microsecond pulse to trigger the sensor
    GPIO.output(PIN_TRIGGER, True)
    time.sleep(0.00001)
    GPIO.output(PIN_TRIGGER, False)

    # Measure the duration of the Echo pulse
    start_time = time.time()
    stop_time = time.time()

    # Save start_time when Echo goes high
    while GPIO.input(PIN_ECHO) == 0:
        start_time = time.time()

    # Save stop_time when Echo goes low
    while GPIO.input(PIN_ECHO) == 1:
        stop_time = time.time()

    # Calculate pulse duration
    time_elapsed = stop_time - start_time

    # Speed of sound is 34300 cm/s.
    # Distance is (time * speed) / 2 (because the sound travels there and back)
    distance = (time_elapsed * 34300) / 2
    return distance


# --- MAIN LOOP ---
try:
    print("Traffic Light Distance System Active... Press Ctrl+C to stop.")
    while True:
        dist = get_distance()
        print(f"Distance: {dist:.1f} cm")

        # --- TRAFFIC LIGHT LOGIC ---
        # Adjust these threshold distances (in cm) to match your preference
        if dist > 30:
            # Something is far away -> Green Light
            set_lights(red=False, yellow=False, green=True)

        elif 15 < dist <= 30:
            # Something is getting closer -> Yellow Light
            set_lights(red=False, yellow=True, green=False)

        else:
            # Something is too close! -> Red Light
            set_lights(red=True, yellow=False, green=False)

        # Wait a brief moment before taking the next measurement
        time.sleep(0.2)

except KeyboardInterrupt:
    print("\nStopping and cleaning up GPIO...")
    # Turn off all lights and reset pins safely
    set_lights(False, False, False)
    GPIO.cleanup()
