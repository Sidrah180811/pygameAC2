import pygame

pygame.init()
white = (0,0,0)

screen= pygame.display.set_mode((640,480))
pygame.display.set_caption("My first game screen")

done = False

while not done:
    screen.fill(white)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit
    pygame.draw.rect(screen, (100,100,100), (50,50,50,30))
    
    pygame.display.flip()