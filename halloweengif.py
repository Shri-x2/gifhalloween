import pyautogui, pygame, time, random
pygame.init()   
w, h = pyautogui.size()
screen = pygame.display.set_mode((w, h))
pygame.display.set_caption("Happy Halloween!")
coordinates = [(100, 100), (300, 300), (500, 500), (700, 700)]
# xy = random.choice(coordinates)
screen.fill("orange")
img1 = pygame.image.load("pumpkin.png")
img1 = pygame.transform.scale(pygame.transform.rotate(img1, -20), (random.choice(coordinates)))
img2 = pygame.image.load("ghost.png")
img2 = pygame.transform.scale(pygame.transform.rotate(img2, 20), (random.choice(coordinates)))
    
font = pygame.font.SysFont("rockwell", 200)   
text = font.render("Happy Halloween!", True, (0, 0, 0))
a, b = 0, 360
while 1:
    screen.fill("orange")
    x,y = random.randint(0,w-200), random.randint(0,h-200)
    a += 10
    img1 = pygame.transform.rotate(img1, a)
    screen.blit(img1, (x, y))
    time.sleep(1)
    pygame.display.update()
    screen.blit(text, (w//2 - text.get_width()//2, h//2 - text.get_height()//2))
    pygame.display.update()
    x,y = random.randint(0,w-200), random.randint(0,h-200)
    b -= 10
    img2 = pygame.transform.rotate(img2, b)
    screen.blit(img2, (x,y))
    print(x, y)
    time.sleep(1)
    pygame.display.update()
    time.sleep(1)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()

    
    


