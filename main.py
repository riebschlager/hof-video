import time
import os
from Phidget22.Phidget import *
from Phidget22.Devices.DigitalInput import *
from video import Player
import config

# Global player instance
player = None

def on_touch(self, state):
    """
    Event handler for the touch sensor.
    Plays the feature video when a touch is detected.
    """
    global player
    if state:
        print("Touch detected!")
        if player:
            # Stop the idle video
            player.stop()
            # Play the feature video
            player.play(config.FEATURE_VIDEO)
            # Wait for it to finish
            player.wait_for_completion()
            # Start the idle video loop again
            player.play_loop(config.IDLE_VIDEO)

def main():
    """
    Main function to run the video player.
    """
    global player
    print("Starting video player...")

    # Check if video files exist
    if not os.path.exists(config.IDLE_VIDEO):
        print(f"Error: Idle video not found at {config.IDLE_VIDEO}")
        return
    if not os.path.exists(config.FEATURE_VIDEO):
        print(f"Error: Feature video not found at {config.FEATURE_VIDEO}")
        return

    # Initialize the player
    player = Player(fullscreen=config.FULLSCREEN)
    player.play_loop(config.IDLE_VIDEO)

    try:
        # Create and configure the touch sensor object
        touch_sensor = DigitalInput()
        touch_sensor.setHubPort(config.PHIDGET_PORT)
        touch_sensor.setIsHubPortDevice(True)
        touch_sensor.setOnStateChangeHandler(on_touch)

        # Open the touch sensor
        touch_sensor.openWaitForAttachment(5000)
        print("Touch sensor connected.")

        # Keep the program running
        while True:
            time.sleep(1)

    except PhidgetException as e:
        print(f"Phidget Exception: {e.code} - {e.details}")
    except RuntimeError as e:
        print(f"Runtime Error: {e}")
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        print("Closing...")
        if player:
            player.stop()
        touch_sensor.close()


if __name__ == "__main__":
    main()
