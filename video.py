import vlc
import time

class Player:
    """
    A simple video player class using python-vlc.
    """
    def __init__(self, fullscreen=True):
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()
        self.player.set_fullscreen(fullscreen)
        self.media = None

    def play(self, video_path):
        """
        Plays a single video file.
        """
        self.media = self.instance.media_new(video_path)
        self.player.set_media(self.media)
        self.player.play()

    def play_loop(self, video_path):
        """
        Plays a video file in a loop.
        """
        self.media = self.instance.media_new(video_path)
        # vlc < 2.2 uses 'input-repeat=-1' but newer versions use a large number.
        # 65535 is effectively infinite for our purposes.
        self.media.add_option('input-repeat=65535')
        self.player.set_media(self.media)
        self.player.play()

    def stop(self):
        """
        Stops the video playback.
        """
        self.player.stop()

    def is_playing(self):
        """
        Checks if the player is currently playing.
        """
        return self.player.is_playing()

    def wait_for_completion(self):
        """
        Waits for the video to finish playing.
        This is a simple polling mechanism. For more advanced use cases,
        VLC events would be better.
        """
        # Give the media a moment to start
        time.sleep(0.5)
        while self.is_playing():
            time.sleep(0.1)
