import pygame
from .events import keyboard
from .settings import Settings

class Player(Settings):
    def __init__(self,speed: int,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.DIRECTION = "right"
        self.CAN_MOVE_RIGHT = True
        self.CAN_MOVE_LEFT = True
        self.ON_GROUND = False
        self.SPEED = speed
        self.Y_VELOCITY = 0
        self.NUMBER_IMAGE = 0
        self.ANIMATION_SPEED = 0
        self.CURRENT_ANIMATION = "idle"
        self.RECT = pygame.Rect(self.X +10, self.Y, self.WIDTH -20, self.HEIGHT -20)
    def move(self):
    
        if keyboard(pygame.K_RIGHT) and self.CAN_MOVE_RIGHT == True:
            self.X += self.SPEED
            self.RECT.x += self.SPEED
            self.DIRECTION = "right"
            if self.CURRENT_ANIMATION != "run":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "run"
            
            self.animation(folder_name="run", image_count=6)
        elif keyboard(pygame.K_LEFT) and self.CAN_MOVE_LEFT == True:
            self.X -= self.SPEED
            self.RECT.x -= self.SPEED
            self.DIRECTION = "left"
            if self.CURRENT_ANIMATION != "run":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "run"
            self.animation(folder_name="run", image_count=6)
        else:
            if self.CURRENT_ANIMATION != "idle":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "idle"
            self.animation(folder_name="idle", image_count = 4)
        
    def gravity(self):
        self.Y_VELOCITY += 0.5
        if self.Y_VELOCITY > 10:
            self.Y_VELOCITY = 10
        self.Y += self.Y_VELOCITY
        self.RECT.y += self.Y_VELOCITY
    def jump(self):
        if keyboard(pygame.K_SPACE) and self.ON_GROUND == True:
            self.Y_VELOCITY = -20
            self.ON_GROUND = False
            
            if self.CURRENT_ANIMATION != "jump":
                self.NUMBER_IMAGE = 0
                self.CURRENT_ANIMATION = "jump"
            
            self.animation(folder_name="jump", image_count=1)
    def blit_rect(self, screen: pygame.Surface):
        pygame.draw.rect(surface = screen, color = (255, 0, 0), rect = self.RECT, width = 5)
    def can_move_down(self, rect_list: list):
        for stone_rect in rect_list:

            if self.RECT.y + self.RECT.height > stone_rect.y and self.RECT.y < stone_rect.y:
                if self.RECT.x  + self.RECT.width - 15 > stone_rect.x and self.RECT.x + 15 < stone_rect.x  + stone_rect.width:
                    self.Y_VELOCITY = 0
                    self.Y = stone_rect.y - self.HEIGHT
                    self.RECT.y = stone_rect.y - self.RECT.height
                    self.ON_GROUND = True
                    break
    def can_move_right(self, rect_list: list):
        for stone_rect in rect_list:

            if self.RECT.y + self.RECT.height > stone_rect.y and self.RECT.y < stone_rect.y + stone_rect.height:
                if self.RECT.x < stone_rect.x and self.RECT.x + self.RECT.width > stone_rect.x:
                    self.CAN_MOVE_RIGHT = False

                    break
                else:
                    self.CAN_MOVE_RIGHT = True
            else:
                self.CAN_MOVE_RIGHT = True

    def can_move_left(self, rect_list: list):
        for stone_rect in rect_list:

            if self.RECT.y + self.RECT.height > stone_rect.y and self.RECT.y < stone_rect.y + stone_rect.height:
                if self.RECT.x < stone_rect.x + stone_rect.width and self.RECT.x + self.RECT.width > stone_rect.x + stone_rect.width:
                    self.CAN_MOVE_LEFT = False
                    break
                else:
                    self.CAN_MOVE_LEFT = True
            else:
                self.CAN_MOVE_LEFT = True
    def can_move_up(self, rect_list: list):
        for stone_rect in rect_list:
            if self.RECT.y < stone_rect.y + stone_rect.height and self.RECT.y + self.RECT.height > stone_rect.y + stone_rect.height:
                if self.RECT.x + self.WIDTH > stone_rect.x  and self.RECT.x < stone_rect.x + stone_rect.width:
                    self.Y_VELOCITY = 0
                    # self.Y = stone_rect.y - self.HEIGHT
                    # self.RECT.y = stone_rect.y - self.RECT.height
    def direction(self):
        if self.DIRECTION == 'right':
            self.load_image(change_direction=False)
        else:
            self.load_image(change_direction=True)
    def animation(self,folder_name:str,image_count:int):
        self.ANIMATION_SPEED += 0.5
        if self.ANIMATION_SPEED % image_count == 0: 
            self.NUMBER_IMAGE += 1 
            if self.NUMBER_IMAGE == image_count:
                self.NUMBER_IMAGE = 0 
            self.NAME_IMAGE = f"{folder_name}/{self.NUMBER_IMAGE}.png" 
            self.direction()
            
            
            
fox = Player(width = 200, height=200,x=600,y=0,name_image="idle/0.png", speed=1)













