import pygame, sys

white = (255,255,255)
grey = (200,200,200)
infected = (255,0,0)
WIDTH = 1000
HEIGHT = 1000
SQUARE_LENGTH = 50
grid = [[0 for _ in range(WIDTH//SQUARE_LENGTH)] for _ in range(HEIGHT//SQUARE_LENGTH)]
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game of Life")

def draw_checker_grid():
    for x in range(WIDTH//SQUARE_LENGTH):
        for y in range(HEIGHT//SQUARE_LENGTH):
            if grid[y][x]==1:col=infected
            elif (x+y)%2==0:col=white
            else:col=grey
            pygame.draw.rect(screen, col, pygame.Rect(x*SQUARE_LENGTH, y*SQUARE_LENGTH, SQUARE_LENGTH, SQUARE_LENGTH))
    pygame.display.update()

def countn(x,y):
    c=0
    for i in range(-1,2):
        for j in range(-1,2):
            if not(i==0 and j==0):
                nx,ny=x+i,y+j
                if 0<=nx<len(grid[0]) and 0<=ny<len(grid):
                    if grid[ny][nx]==1:c+=1
    return c

while True:
    draw_checker_grid()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:pygame.quit();sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx,my=pygame.mouse.get_pos()
            grid[my//SQUARE_LENGTH][mx//SQUARE_LENGTH]=1-grid[my//SQUARE_LENGTH][mx//SQUARE_LENGTH]
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                newg=[row[:] for row in grid]
                for x in range(len(grid[0])):
                    for y in range(len(grid)):
                        n=countn(x,y)
                        if grid[y][x]==1:
                            if n<2 or n>3:newg[y][x]=0
                        elif n==3:newg[y][x]=1
                grid=newg
