import pygame
import pytmx
from .path import find_path
class Map:
    def __init__(self,level:str):
        self.TILEMAP = pytmx.load_pygame(find_path(file_name=level,folder_name="tilemap"))
        self.TILE_HEIGHT = self.TILEMAP.tileheight
        self.TILE_WIDHT = self.TILEMAP.tilewidth
    def blit_level(self, screen = pygame.Surface):
        self.LAYERS_IDS = self.TILEMAP.visible_tile_layers
        for layers_id in self.LAYERS_IDS:
            layer = self.TILEMAP.layers[layers_id]
            for x,y,cell_number in layer:
                if cell_number != 0:
                    cell_image = self.TILEMAP.get_tile_image_by_gid(cell_number)
                    screen.blit(cell_image,(x * self.TILE_WIDHT,y * self.TILE_HEIGHT))
    def blit_collision(self,screen:pygame.Surface):
        self.COLLISION = self.TILEMAP.get_layer_by_name("collision")
        for tile in self.COLLISION:
            tile_rect = pygame.Rect(tile.x,tile.y,tile.width,tile.height,)
            pygame.draw.rect(surface=screen, color = (255, 0, 0), rect = tile_rect, width = 5)
    def create_colision(self):
        rect_list = []
        self.COLLISION = self.TILEMAP.get_layer_by_name("collision")
        for tile in self.COLLISION:
            tile_rect = pygame.Rect(tile.x, tile.y, tile.width, tile.height)
            rect_list.append(tile_rect)
        return rect_list
map = Map("level.tmx") 

