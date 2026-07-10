import random 

ROWS = 21
COLS = 21 
CELL_SIZE = 30

WIDTH = ROWS * CELL_SIZE
HEIGHT = COLS * CELL_SIZE

class Cell: 
    def __init__(self, row, col):
        self.row = row 
        self.col = col 

        # Init every cell as a wall at the beginning 
        self.wall = True 

        self.visited = False

        # Distance to the start to calculate path
        self.distance = 0 
       
grid = []

for r in range(ROWS): 
    row = []

    # Amount of cols = amount of cells in one row
    for c in range(COLS):
        row.append(Cell(r, c))

    grid.append(row)

stack = []
current = grid[1][1]
last_cell = current
max_distance = 0

current.wall = False 
current.visited = True

'''
    Generating the maze with walls around it, 
    Starting position is (1,1) instead of (0,0), 
    Moving 2 cells at the time and removing the wall between them. 
'''
def get_neighbors(cell): 
    neighbors = []

    r = cell.row 
    c = cell.col 

    directions = [
        (-2, 0), # up  
        (0, 2), # right 
        (2, 0), # down 
        (0, -2), # left
    ]

    for dr, dc in directions:
        new_row = r + dr 
        new_col = c + dc 

        # Check boundaries to prevent going outside the grid 
        if 0 <= new_row < ROWS and 0 <= new_col < COLS: 
            neighbor = grid[new_row][new_col]
            
            if not neighbor.visited: 
                neighbors.append(neighbor)

    return neighbors

# Remove wall to create path
def remove_wall(current, next_cell): 
    r1, c1 = current.row, current.col 
    r2, c2 = next_cell.row, next_cell.col

    mid_row = (r1 + r2) // 2 
    mid_col = (c1 + c2) // 2

    grid[mid_row][mid_col].wall = False 
    grid[mid_row][mid_col].visited = True 
    next_cell.wall = False


def generate_step(): 
    global current 

    # Tracking distance to finish
    global last_cell
    global max_distance

    neighbors = get_neighbors(current)

    if neighbors: 
        next_cell = random.choice(neighbors)
        
        stack.append(current)
        remove_wall(current, next_cell)
        next_cell.visited = True 

        next_cell.distance = current.distance + 1
        if next_cell.distance > max_distance:
            max_distance = next_cell.distance
            last_cell = next_cell
        
        current = next_cell

    # If there are no neighbors and there are saved cells then go backwards 
    elif stack: 
        # Pop last element and go back to previous one if dead end is hit 
        current = stack.pop()

    else: 
        return True # Finished
    
    return False 


finished = False

while not finished:
    finished = generate_step()

start = grid[1][1]
finish = last_cell

def maze_to_text(grid, start, finish):
    maze_text = ""

    for row in grid:
        line = ""
        for cell in row:
            if cell == start:
                line += "S"
            elif cell == finish:
                line += "F"
            elif cell.wall:
                line += "#"
            else:
                line += " "

        maze_text += line + "\n"

    return maze_text

def print_maze():
    print(maze_to_text(grid, start, finish))

def save_maze(filename):
    maze_text = maze_to_text(grid, start, finish)

    with open(filename, "w") as file:
        file.write(maze_text)

saving = False

if __name__ == "__main__":
    print_maze()
    
    if saving:
        save_maze("maze.txt")