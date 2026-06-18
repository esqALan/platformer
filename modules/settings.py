import pygame
from .path import find_path

class Settings:
    def __init__(self, width: int, height: int, x: int, y: int, name_image: str):
        self.WIDTH = width
        self.HEIGHT = height
        self.X = x
        self.Y = y
        self.NAME_IMAGE = name_image
        self.load_image(change_direction=False) #візіваєм метод одін раз прі созданіі обьекта 
    def load_image(self, change_direction: bool):
        self.IMAGE = pygame.image.load(find_path(self.NAME_IMAGE, "player"))
        self.IMAGE = pygame.transform.scale(self.IMAGE, (self.WIDTH, self.HEIGHT))
        self.IMAGE = pygame.transform.flip(self.IMAGE,change_direction, False )
    def blit_image(self, screen: pygame.Surface):
        screen.blit(self.IMAGE, (self.X,self.Y))
    
            
