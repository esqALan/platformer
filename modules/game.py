import pygame
from .app import screen
from .events import quit_game
from .player import fox
from .app import FPS, clock
from .map import map
from .music import music
def run():
    music.load_music()
    music.play_music()
    game = True
    while game:
        for event in pygame.event.get():
            if quit_game(event):
                game=False
        screen.fill((255,0,255))
        
        
        map.blit_level(screen=screen)
        map.blit_collision(screen=screen)
        fox.blit_image(screen= screen)
        fox.move()
        fox.gravity()
        fox.direction()

        # stone1.blit_image(screen=screen)
        fox.gravity()
        map_rect_list = map.create_colision()
        fox.can_move_down(map_rect_list)
        fox.can_move_right(map_rect_list)
        fox.can_move_left(map_rect_list)
        fox.can_move_up(map_rect_list)
        print(fox.CAN_MOVE_RIGHT, fox.CAN_MOVE_LEFT)
        fox.jump()
        fox.blit_rect(screen=screen)
        # stone.blit_image(screen=screen)


        pygame.display.flip()
        clock.tick(FPS)