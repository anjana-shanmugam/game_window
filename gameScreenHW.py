import pygame
pygame.init()
window=pygame.display.set_mode((500,500))
a=None
while not a:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
        pygame.display.flip()