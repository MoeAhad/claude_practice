import winsound
import os

# Get path to bell.wav in same directory
file_path = os.path.join(os.path.dirname(__file__), "bell.wav")

# Play the sound
winsound.PlaySound(file_path, winsound.SND_FILENAME)