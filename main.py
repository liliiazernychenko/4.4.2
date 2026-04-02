import turtle
CELL_SIZE = 100
OFFSET = 150
class Figure:
    def __init__(self):
        self.x = 0
        self.y = 0
    def setPosition(self, x, y):
        self.x = x
        self.y = y
    def show(self):
        self.draw("black")
    def hide(self):
        turtle.clear()
    def draw(self, color):
        pass

class Cross(Figure):
    def draw(self, color):
        size = 25

        turtle.penup()
        turtle.goto(self.x - size, self.y - size)
        turtle.pendown()
        turtle.color(color)
        turtle.goto(self.x + size, self.y + size)

        turtle.penup()
        turtle.goto(self.x - size, self.y + size)
        turtle.pendown()
        turtle.goto(self.x + size, self.y - size)
        turtle.penup()

class Circle(Figure):
    def draw(self, color):
        radius = 25

        turtle.penup()
        turtle.goto(self.x, self.y - radius)
        turtle.pendown()
        turtle.color(color)
        turtle.circle(radius)
        turtle.penup()

class Grid(Figure):
    def draw(self, color):
        turtle.color(color)
        for x in [-CELL_SIZE/2, CELL_SIZE/2]:
            turtle.penup()
            turtle.goto(x, -OFFSET)
            turtle.pendown()
            turtle.goto(x, OFFSET)
        for y in [-CELL_SIZE/2, CELL_SIZE/2]:
            turtle.penup()
            turtle.goto(-OFFSET, y)
            turtle.pendown()
            turtle.goto(OFFSET, y)

        turtle.penup()

class Game:
    def __init__(self):
        self.board = [[None]*3 for _ in range(3)]
        self.turn = "X"

        self.grid = Grid()
        self.grid.setPosition(0, 0)
        self.grid.show()

        turtle.onscreenclick(self.click)
        turtle.listen()
    def click(self, x, y):
        col = int((x + OFFSET) // CELL_SIZE)
        row = int((y + OFFSET) // CELL_SIZE)
        if 0 <= row < 3 and 0 <= col < 3:
            if self.board[row][col] is None:
                screen_x = -OFFSET + col * CELL_SIZE + CELL_SIZE / 2
                screen_y = -OFFSET + row * CELL_SIZE + CELL_SIZE / 2
                if self.turn == "X":
                    fig = Cross()
                    self.board[row][col] = "X"
                    self.turn = "O"
                else:
                    fig = Circle()
                    self.board[row][col] = "O"
                    self.turn = "X"

                fig.setPosition(screen_x, screen_y)
                fig.show()

turtle.speed(0)
turtle.hideturtle()
game = Game()

turtle.done()
