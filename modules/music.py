import pygame
from .path import find_path

pygame.mixer.init()

class Music():
    def __init__(self,volume:int,song_name:str):
        self.VOLUME = volume
        self.SONG_NAME = song_name
    def load_music(self):
        path_to_music = find_path(file_name= self.SONG_NAME, folder_name= "music")
        pygame.mixer.music.load(path_to_music)
        
    def play_music(self):
        pygame.mixer.music.play(loops=-1)
        pygame.mixer.music.set_volume(0.5)

music = Music(volume=1, song_name="time_for_adventure.mp3")