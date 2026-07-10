import pygame as pg 
from maze_generator import WIDTH, HEIGHT, CELL_SIZE, ROWS, COLS, grid, current, generate_step, finish

FPS = 60 
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Maze Generator")
clock = pg.time.Clock()

def draw(): 
    screen.fill(BLACK)
    # finish = grid[ROWS - 2][COLS - 2]

    for row in grid: 
        for cell in row: 
            x = cell.col * CELL_SIZE
            y = cell.row * CELL_SIZE

            if not cell.wall: 
                pg.draw.rect(screen, WHITE, (x, y, CELL_SIZE, CELL_SIZE))
            
    pg.draw.rect(screen, BLUE, (current.col * CELL_SIZE, current.row * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pg.draw.rect(screen, GREEN, (finish.col * CELL_SIZE, finish.row * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    pg.display.update()

running = True 
finished = False

def visualize_maze():
    while running: 
        clock.tick(FPS)

        for event in pg.event.get():

            if event.type == pg.QUIT:
                running = False

        if not finished:
            finished = generate_step()

        draw()

    pg.quit()

if __name__ == "__main__": 
    visualize_maze()