import pygame

def keyboard(key):
    # функция возрощает спісок всех клавиш 
    # показует какая клавиша била нажата
    key_list = pygame.key.get_pressed()
    if key_list[key]:
        return True
