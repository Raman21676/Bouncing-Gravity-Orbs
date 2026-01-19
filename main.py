import turtle
import random

# --- Constants ---
GRAVITY = -0.1
BOUNCE_RETAIN = 0.8  # Loses 20% energy on each bounce
WIDTH = 600
HEIGHT = 600

# --- Setup ---
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("black")
screen.title("Turtle Physics Sandbox: Gravity & Collision")
screen.tracer(0)

balls = []


class Ball(turtle.Turtle):
    def __init__(self):
        super().__init__(shape="circle")
        self.penup()
        self.color(random.choice(["cyan", "magenta", "gold", "white", "lime"]))

        # Random starting position (top half of screen)
        self.goto(random.randint(-250, 250), random.randint(0, 250))

        # Physics properties
        self.dy = 0  # Vertical velocity
        self.dx = random.randint(-3, 3)  # Horizontal velocity

    def move(self):
        # Apply Gravity
        self.dy += GRAVITY

        # Move the ball
        new_y = self.ycor() + self.dy
        new_x = self.xcor() + self.dx
        self.goto(new_x, new_y)

        # Check for Floor Collision (Bottom of screen)
        if self.ycor() < -280:
            self.sety(-280)
            self.dy *= -1  # Reverse direction
            self.dy *= BOUNCE_RETAIN  # Lose energy

        # Check for Wall Collisions
        if self.xcor() > 280 or self.xcor() < -280:
            self.dx *= -1


# Function to spawn a new ball on click
def spawn_ball(x, y):
    new_ball = Ball()
    new_ball.goto(x, y)  # Spawn where user clicked
    balls.append(new_ball)


screen.listen()
screen.onscreenclick(spawn_ball)

# Initial batch of balls
for _ in range(5):
    balls.append(Ball())

# --- Game Loop ---
while True:
    screen.update()
    for ball in balls:
        ball.move()

        # Optional: Stop small jittering when ball stops bouncing
        if abs(ball.dy) < 0.1 and ball.ycor() < -279:
            ball.dy = 0