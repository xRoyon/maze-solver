maze_file = "maze.txt"

def load_maze(filename):
    with open(filename) as file: 
        maze = [list(line.rstrip("\n")) for line in file]
   
    start = None 
    finish = None

    for r in range(len(maze)): 
        for c in range(len(maze[r])):
            if maze[r][c] == "S": 
                start = (r, c)
            if maze[r][c] == "F": 
                finish = (r, c)

    return maze, start, finish

def get_neighbors(maze, position):
    row, col = position 

    directions = [
        ("up", (row - 1, col)),
        ("down", (row + 1, col)),
        ("left", (row, col - 1)), 
        ("right", (row, col + 1))
    ]

    neighbors = []

    for action, (r, c) in directions:
        # Inside-gird check 
        if 0 <= r < len(maze) and 0 <= c < len(maze[0]):
            if maze[r][c] != "#":
                neighbors.append((r, c))

    return neighbors
    
def reconstruct_path(parent, start, finish):
    path = []

    current = finish
    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)
    path.reverse()

    return path

method = "bfs"

def search(maze, start, finish):
    frontier = []
    frontier.append(start)

    visited = set()
    visited.add(start)

    parent = {}

    while frontier:
        if method == "bfs":
            current = frontier.pop(0)
        elif method == "dfs": 
            current = frontier.pop()
        else: 
            raise Exception("Incorrect search algorithm.")
        
        if current == finish:
            return reconstruct_path(parent, start, finish)

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited: 
                visited.add(neighbor)
                parent[neighbor] = current
                frontier.append(neighbor)
      
    return None

def print_solution(maze, path):
    display = [row[:] for row in maze]
    
    for row, col in path: 
        if display[row][col] not in ["S", "F"]: 
            display[row][col] = "*"

    for row in display: 
        print("".join(row))

maze, start, finish = load_maze(maze_file)
path = search(maze, start, finish)

if path: 
    print_solution(maze, path)
else:
    print("No solution.")