import pygame, pygame.locals

HEIGHT = 600
WIDTH = 600

screen = pygame.display.set_mode((500,500))

bg = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Rocket game/images/space.png")
bg = pygame.transform.scale(bg,(WIDTH-100,HEIGHT-100))
screen.blit(bg,(0,0))

rocket = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Rocket game/images/rocket.png")
rocket = pygame.transform.scale(rocket,(100,100))
screen.blit(rocket,(0,0))

pygame.display.update()

class Player():
   def __init__(self):
       self.image = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Rocket game/images/rocket.png")
       self.image = pygame.transform.scale(self.image,(100,100))
       self.rect = self.image.get_rect()

   def update(self,pressed_keys):
      
      if pressed_keys[pygame.K_UP]:
         self.rect.move_ip(0,-5)
         
      if pressed_keys[pygame.K_DOWN]:
         self.rect.move_ip(0,5)
         
      if pressed_keys[pygame.K_LEFT]:
         self.rect.move_ip(-5,0)
         
      if pressed_keys[pygame.K_RIGHT]:
         self.rect.move_ip(5,0)

player = Player()

while True:
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         pygame.quit()
         exit(0)
   pressed_keys = pygame.key.get_pressed()
   player.update(pressed_keys)

   bg = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Rocket game/images/space.png")
   bg = pygame.transform.scale(bg,(WIDTH-100,HEIGHT-100))
   screen.blit(bg,(0,0))
   
   player.draw()
   pygame.display.update()




    
    
