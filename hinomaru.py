import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("日の丸")
running = True
WHITE = (255, 255, 255)
RED = (255, 0, 0)
x = 400

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(WHITE)
    pygame.draw.circle(screen, RED, (x, 300), 120)
    pygame.display.flip()
    x += 1
    
pygame.quit()