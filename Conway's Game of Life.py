import time
import random
import keyboard
import os



class Game:
    def __init__(self):

        self.paused = False

        # PyCharm's run console isn't a real terminal, so this raises there.
        try:
            size = os.get_terminal_size()
            width = (size.columns - 3) // 2
            height = size.lines - 3
            if width < 10 or height < 10:
                raise OSError
        except OSError:
            width = 58
            height = 27
        self.width = width
        self.height = height
        self.grid = [[Cell(x, y) for x in range(self.width)] for y in range(self.height)]
        self.wall_char = "██"
        self.cursor = Cursor(self.width // 2, self.height // 2)
    def draw(self):
        output = "\033[H"
        output += self.wall_char * (self.width + 2)
        output += "\n"
        for row in self.grid:
            output += self.wall_char
            for cell in row:
                if self.paused and cell.x == self.cursor.x and cell.y == self.cursor.y:
                    output += self.cursor.symbol
                else:
                    output += cell.get_texture
            output += self.wall_char
            output += "\n"
        output += self.wall_char * (self.width + 2)
        print(output)

    def count_neighbours(self, cell):
        count = 0
        for y in [-1, 0, 1]:
            for x in [-1, 0, 1]:
                if x == 0 and y == 0:
                    continue
                else:
                    neighbour_x = (cell.x + x) % self.width
                    neighbour_y = (cell.y + y) % self.height
                    neighbour_cell = self.grid[neighbour_y][neighbour_x]
                    if neighbour_cell.alive:
                        count += 1
        return count

    def update(self):
        # Phase 1: The Survey
        for row in self.grid:  # Grab a row
            for cell in row:  # Grab the actual cell in that row
                count = self.count_neighbours(cell)

                if count < 2:
                    cell.next_state = False
                elif count == 3 and not cell.alive:
                    cell.next_state = True
                elif (count == 2 or count == 3) and cell.alive:
                    cell.next_state = True
                elif count > 3:
                    cell.next_state = False

        # Phase 2: The Big Switch
        for row in self.grid:
            for cell in row:
                cell.alive = cell.next_state

    def main_loop(self):
        step_time = 0.01
        while True:

            if keyboard.is_pressed("e"):
                self.paused = not self.paused
                time.sleep(0.3)
            if keyboard.is_pressed("r"):
                if keyboard.is_pressed("r"):
                    for row in self.grid:
                        for cell in row:
                            cell.alive = False
                            my_game.draw()
            if keyboard.is_pressed("u"):
                # Decrease the delay (make it faster), but stay above 0.001
                step_time = max(0.001, step_time - 0.01)
                time.sleep(0.1)

            if keyboard.is_pressed("j"):
                # Increase the delay (make it slower)
                step_time += 0.01
                time.sleep(0.1)

            if self.paused:

                if keyboard.is_pressed("space"):


                    target = self.grid[self.cursor.y][self.cursor.x]
                    target.alive = not target.alive
                    self.draw()
                    time.sleep(0.1)

                if keyboard.is_pressed("w"):
                    self.cursor.move(0, -1, self.width, self.height)
                    my_game.draw()
                if keyboard.is_pressed("s"):
                    self.cursor.move(0, 1, self.width, self.height)
                    my_game.draw()
                if keyboard.is_pressed("a"):
                    self.cursor.move(-1, 0, self.width, self.height)
                    my_game.draw()
                if keyboard.is_pressed("d"):
                    self.cursor.move(1, 0, self.width, self.height)
                    my_game.draw()
                time.sleep(0.05)

                if keyboard.is_pressed("m"):
                    my_game.update()
                    my_game.draw()
                    time.sleep(0.1)

            if not self.paused:
                my_game.draw()
                my_game.update()
                time.sleep(float(step_time))
                print("\033[?25l", end="")
            else:
                time.sleep(0.01)
                print("\033[?25l", end="")


class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = random.random() < 0.2
        self.alive_texture = "██"
        self.dead_texture = "  "
        self.next_state = False

    @property
    def get_texture(self):
        return self.alive_texture if self.alive else self.dead_texture


class Cursor:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.symbol = "><" # Something distinct like brackets

    def move(self, dx, dy, w, h):
        self.x = (self.x + dx) % w
        self.y = (self.y + dy) % h


my_game = Game()

my_game.main_loop()


