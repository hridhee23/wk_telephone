import os
import time
import pygame
from gpiozero import DigitalInputDevice

AUDIO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audio")
AUDIO_FILE = os.path.join(AUDIO_DIR, "main_audio.mp3")

# GPIO pin connected to hook switch
hook = DigitalInputDevice(17, pull_up=True, bounce_time=0.1)

# Audio setup
pygame.mixer.init()
pygame.mixer.music.load(AUDIO_FILE)
pygame.mixer.music.set_volume(1.0)

print("Ready. Waiting for handset...")

while True:
    if hook.value == 0:  # switch activated (handset lifted)
        if not pygame.mixer.music.get_busy():
            print("Handset lifted - playing audio")
            pygame.mixer.music.play(-1)  # loop indefinitely
    else:  # switch deactivated (handset down)
        if pygame.mixer.music.get_busy():
            print("Handset down - stopping audio")
            pygame.mixer.music.fadeout(500)

    time.sleep(0.1)
