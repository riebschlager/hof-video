# Raspberry Pi Phidgets Video Player

This project is a simple video player for the Raspberry Pi 5 that plays a looping idle video and a feature video when a Phidgets touch sensor is activated.

## Features

- Plays an idle video in a loop.
- Plays a feature video on touch input.
- Fullscreen video playback.
- Configurable for different screen resolutions and orientations.
- Runs automatically on boot.

## Hardware Requirements

- Raspberry Pi 5
- Phidgets 1129_1B Touch Sensor
- Phidgets VINT Hub (e.g., HUB0000)
- A screen compatible with the Raspberry Pi

## Software Requirements

- Raspberry Pi OS (64-bit with desktop recommended)
- Python 3
- VLC Media Player

## Setup

### 1. Hardware Setup

1.  Connect the Phidgets 1129_1B Touch Sensor to port 0 on your Phidgets VINT Hub.
2.  Connect the VINT Hub to one of the USB ports on the Raspberry Pi.
3.  Connect your screen to the Raspberry Pi.

### 2. Software Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd rpi-phidgets-video-player
    ```

2.  **Install system dependencies:**
    This project requires the VLC library and headers.
    ```bash
    sudo apt-get update
    sudo apt-get install -y vlc libvlc-dev
    ```

3.  **Install Python dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

### 3. Configuration

1.  **Add your videos:**
    Place your idle and feature videos in the `media/` directory. By default, the application looks for `idle.mp4` and `feature.mp4`.

2.  **Edit the configuration file:**
    Open the `config.py` file to change the video file names or other settings if needed.
    ```python
    # config.py
    IDLE_VIDEO = "media/idle.mp4"
    FEATURE_VIDEO = "media/feature.mp4"
    PHIDGET_PORT = 0
    FULLSCREEN = True
    ```

3.  **Screen Orientation:**
    To change the screen orientation, you need to edit the `/boot/config.txt` file. For example, to rotate the screen 90 degrees, add the following line:
    ```
    display_rotate=1
    ```
    See the official Raspberry Pi documentation for more options. A reboot is required after changing this setting.

### 4. Running the Application

To run the application manually from the terminal:
```bash
source venv/bin/activate
python3 main.py
```

### 5. Autostart on Boot

To make the application run automatically when the Raspberry Pi boots up, you can use the provided systemd service file.

1.  **Edit the service file:**
    The `video_player.service` file assumes your project is located at `/home/pi/rpi-phidgets-video-player`. If you have cloned it to a different location, you will need to update the `WorkingDirectory` and `ExecStart` paths in the service file.

2.  **Install the service:**
    ```bash
    sudo cp video_player.service /etc/systemd/system/
    sudo systemctl daemon-reload
    sudo systemctl enable video_player.service
    ```

3.  **Start the service:**
    ```bash
    sudo systemctl start video_player.service
    ```
    The video player should now start. It will also start automatically on the next boot.

4.  **Viewing logs:**
    To see the output of the application when it's running as a service, you can use `journalctl`:
    ```bash
    journalctl -u video_player.service -f
    ```
