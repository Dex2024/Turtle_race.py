import random
from turtle import Turtle, Screen

# Create a Turtle object by calling the constructor
tim = Turtle()

# Create a Screen object
screen = Screen()
screen.setup(width=500, height=400)

# Ask user which turtle will win the race
user = screen.textinput(title="Turtle race", prompt="Which turtle do you think will win the race? ")

# Define colors and y placements for the turtles
colors = ["red", "green", 'purple', 'yellow', "orange", "blue"]
y_placement = (-70, -40, -10, 20, 50, 80)
all_turtles = []

# Create six turtle objects with different colors and y-positions
for turtle_index in range(0, 6):
    new_turtles = Turtle(shape="turtle")
    new_turtles.color(colors[turtle_index])
    new_turtles.penup()
    new_turtles.goto(x=-230, y=y_placement[turtle_index])
    all_turtles.append(new_turtles)

if user:
    race_starts = True

while race_starts:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            race_starts = False
            winner = turtle.pencolor()
            if winner == user:
                print(f"win, the {winner} turtle is the winner")
            else:
                print(f"lose, the {winner} turtle is the winner")
        rand_distance = random.randint(0, 20)
        turtle.forward(rand_distance)


# Exit the screen on click
screen.exitonclick()
