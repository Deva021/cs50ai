import sys

class Node():
    def __init__(self, action, parent, state):
        self.action = action
        self.parent = parent
        self.state = state

class StackFrontier():
    def __init__(self):
        self.frontier = []
    def add(self, node):
        self.frontier.append(node)
    def contains_state(self, state):  # Changed naming
        return any(node.state == state for node in self.frontier)
    def empty(self):
        return len(self.frontier) == 0
    def remove(self):
        if self.empty():
            raise Exception("Empty Frontier.")
        else:
            node = self.frontier[-1]
            self.frontier = self.frontier[:-1]
            return node

class QueueFrontier(StackFrontier):
    def remove(self):
        if self.empty():
            raise Exception("Empty frontier")
        else:
            node = self.frontier[0]
            self.frontier = self.frontier[1:]
            return node
    
class Maze():
    def __init__(self, filename):
        # Read file and set the height and width
        with open(filename) as f:
            contents = f.read()
        # Validate Start and Goal
        if contents.count("A") != 1:
            raise Exception("Maze must have exactly 1 starting point")
        if contents.count("B") != 1:
            raise Exception("Maze must have exactly 1 goal.")
        # Determine height and width
        contents = contents.splitlines()
        self.height = len(contents)
        self.width = max(len(line) for line in contents)
        # Keep track of walls
        self.walls = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                try:
                    if contents[i][j] == "A":
                        self.start = (i, j)
                        row.append(False)
                    elif contents[i][j] == "B":
                        self.goal = (i, j)
                        row.append(False)
                    elif contents[i][j] == " ":
                        row.append(False)
                    else:
                        row.append(True)
                except IndexError:
                    row.append(False)
            self.walls.append(row)    

        self.solution = None
    def print(self):
        solution = self.solution[1] if self.solution is not None else None
        print()
        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                if col:
                    print("\u2588", end="")
                elif (i, j) == self.start:
                    print("A", end="")
                elif (i, j) == self.goal:
                    print("B", end="")
                elif solution is not None and (i, j) in solution:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()
        print()
    def neighbors(self, state):
        row, col = state
        candidates = [
            ("up", (row - 1, col)),
            ("down", (row + 1, col)),
            ("left", (row, col - 1)),
            ("right", (row, col + 1))
        ]

        result = []
        for action, (r, c) in candidates:
            if 0 <= r < self.height and 0 <= c < self.width and not self.walls[r][c]:
                result.append((action, (r, c)))
        return result
    def solve(self):
        """Finds a solution to a maze if one exists"""

        # Keep track of number of states explored
        self.num_explored = 0  # Changed naming

        # Initialize the frontier to the starting position
        start = Node(state=self.start, action=None, parent=None)
        frontier = QueueFrontier()
        frontier.add(start)

        # Initialize and empty explored set
        self.explored = set()

        # Keep looping until solution found
        while True:
            # if nothing left in frontier, then no path
            if frontier.empty():
                raise Exception("No solution.")
            
            # Choose a node from frontier
            node = frontier.remove()
            self.num_explored += 1  # Changed naming
            
            # If the node is the goal, then we have a solution
            if node.state == self.goal:
                cell = []
                actions = []
                while node.parent is not None:
                    cell.append(node.state)
                    actions.append(node.action)
                    node = node.parent
                cell.reverse()
                actions.reverse()
                self.solution = (actions, cell)
                return
            
            # Mark node as explored
            self.explored.add(node.state)

            # Add neighbor to the frontier
            for action, state in self.neighbors(node.state):
                if not frontier.contains_state(state) and state not in self.explored:  # Changed naming
                    child = Node(state=state, parent=node, action=action)
                    frontier.add(child)

    def output_image(self, filename, show_solution=True, show_explored=False):  # Changed naming
        from PIL import ImageDraw, Image
        cellSize = 50
        cellBorder = 2

        # Create a blank Canvas
        img = Image.new(
            "RGBA",
            (self.width * cellSize, self.height * cellSize),
            "black"
        )
        draw = ImageDraw.Draw(img)

        solution = self.solution[1] if self.solution is not None else None  # Corrected typo
        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                # Walls
                if col:
                    fill = (40, 40, 40)

                # Start
                elif (i, j) == self.start:
                    fill = (255, 0, 0)
                
                # Goal
                elif (i, j) == self.goal:
                    fill = (0, 171, 28)
                
                # Solution
                elif solution is not None and show_solution and (i, j) in solution:
                    fill = (220, 235, 113)

                # Explored
                elif solution is not None and show_solution and (i, j) in self.explored:
                    fill = (212, 97, 85)

                # Empty cell
                else:
                    fill = (237, 240, 252)
                
                # Draw cell
                draw.rectangle(
                    [(j * cellSize + cellBorder, i * cellSize + cellBorder),
                    ((j + 1) * cellSize - cellBorder, (i + 1) * cellSize - cellBorder)],
                    fill=fill
                )
        img.save(filename)


if len(sys.argv) != 2:
    sys.exit("Usage: python maze.py maze.txt")
m = Maze(sys.argv[1])
print("Maze:")
m.print()
print("Solving....")
m.solve()
print("States Explored:", m.num_explored)  # Changed naming
print("Solution:")
m.print()
m.output_image("maze.png", show_explored=True)  # Changed naming