import turtle

def draw_pythagoras_tree(t, length, level):
    """Recursively draws the Pythagoras Tree fractal branches."""
    if level == 0:
        return
    
    # Draw the trunk/branch
    t.forward(length)
    
    # Right branch
    t.left(45)
    draw_pythagoras_tree(t, length * 0.7, level - 1)
    
    # Left branch
    t.right(90)
    draw_pythagoras_tree(t, length * 0.7, level - 1)
    
    # Return to the base of the current branch
    t.left(45)
    t.backward(length)

def main_task2():
    window = turtle.Screen()
    window.title("Pythagoras Tree Visualization")
    
    t = turtle.Turtle()
    t.speed(0)  # Maximum speed for drawing
    t.left(90)  # Point upwards
    t.penup()
    t.goto(0, -250) # Position at the bottom of the screen
    t.pendown()
    
    # Get user input for depth
    try:
        level = int(window.numinput("Recursion Depth", "Enter level (e.g., 7):", 7, minval=1, maxval=12))
        draw_pythagoras_tree(t, 100, level)
    except (TypeError, ValueError):
        pass
    
    print("Drawing complete. Click on the window to close.")
    window.exitonclick()

if __name__ == "__main__":
    main_task2()