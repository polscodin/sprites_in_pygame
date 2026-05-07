import pygame
import time

pygame.init()

WIDTH = 800
HEIGHT = 600
#set dimensions of the screen
screen= pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("sprites in pygame")
#main loop



class Player(pygame.sprite.Sprite,):
    def __init__(self):
        super().__init__()
        self.rocket = pygame.image.load("rocket.png").convert_alpha()
        self.rocket = pygame.transform.scale(self.rocket,(70,100))
        self.rect = self.rocket.get_rect()

    def update(self,keypressed):
        if keypressed[pygame.K_UP]:
            self.rect.move_ip(0,-5)
        if keypressed[pygame.K_RIGHT]:
            self.rect.move_ip(5,0)
        if keypressed[pygame.K_DOWN]:
            self.rect.move_ip(0,+5)
        if keypressed[pygame.K_LEFT]:
            self.rect.move_ip(0,-5)
        
        if self.rect.left <= 0:
            self.rect.left = 0
        elif self.rect.right >= WIDTH:
            self.rect.right = WIDTH
        elif self.rect.bottom >= HEIGHT:
            self.rect.bottom = HEIGHT
        elif self.rect.top <= 0:
            self.rect.top = 0
        
sprites = pygame.sprite.Group()

def start_game():
    rocket1 = Player()
    sprites.add(rocket1)               
    while True:
        #quit event to close the screen
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        keypressed = pygame.key.get_pressed()
        rocket1.update(keypressed)
        spacebg = pygame.image.load("spacebg.png")
        screen.blit(spacebg)
        sprites.draw(screen)
        pygame.display.update()
        
        #update the display
        pygame.display.update()

start_game()

