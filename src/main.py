import os
from gpiozero import DigitalInputDevice
import pygame
import time

AUDIO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audio")

hook = DigitalInputDevice(17, pull_up=True, bounce_time=0.1)

pygame.mixer.pre_init(44100, -16, 2, 4096)
pygame.mixer.init()

startup = pygame.mixer.Sound(os.path.join(AUDIO_DIR, "startup.mp3"))
startup.set_volume(1.0)
startup.play()
pygame.time.wait(int(startup.get_length() * 1000))

pygame.mixer.music.load(os.path.join(AUDIO_DIR, "main_audio.mp3"))
pygame.mixer.music.set_volume(1.0)


def update():
    if hook.value == 0:  # handset lifted
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play(-1)
    else:  # handset on cradle
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.fadeout(500)


print("Running...")

while True:
    update()
    time.sleep(0.1)
