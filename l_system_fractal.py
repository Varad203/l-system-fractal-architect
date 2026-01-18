import tkinter as tk
import turtle

# -------- L-System Engine --------
def expand_lsystem(axiom, rules, iterations):
    current = axiom
    for _ in range(iterations):
        next_string = ""
        for ch in current:
            next_string += rules.get(ch, ch)
        current = next_string
    return current

# -------- Drawing Engine --------
def draw_lsystem(t, instructions, angle, step=5):
    stack = []
    t.speed(0)
    turtle.tracer(0, 0)

    for cmd in instructions:
        if cmd == "F":
            t.forward(step)
        elif cmd == "+":
            t.right(angle)
        elif cmd == "-":
            t.left(angle)
        elif cmd == "[":
            stack.append((t.position(), t.heading()))
        elif cmd == "]":
            pos, head = stack.pop()
            t.penup()
            t.goto(pos)
            t.setheading(head)
            t.pendown()

    turtle.update()

# -------- GUI --------
def generate():
    t.clear()
    axiom = axiom_entry.get()
    rules_input = rules_entry.get()
    angle = float(angle_entry.get())
    iterations = int(iter_entry.get())

    rules = {}
    for rule in rules_input.split(","):
        k, v = rule.split(":")
        rules[k.strip()] = v.strip()

    result = expand_lsystem(axiom, rules, iterations)
    draw_lsystem(t, result, angle)

root = tk.Tk()
root.title("L-System Fractal Architect")

canvas = tk.Canvas(root, width=800, height=600)
canvas.grid(row=0, column=0, rowspan=10)

screen = turtle.TurtleScreen(canvas)
t = turtle.RawTurtle(screen)
t.left(90)
t.penup()
t.goto(0, -250)
t.pendown()

tk.Label(root, text="Axiom").grid(row=0, column=1)
axiom_entry = tk.Entry(root)
axiom_entry.insert(0, "F")
axiom_entry.grid(row=0, column=2)

tk.Label(root, text="Rules (F:FF+[+F-F-F]-[-F+F+F])").grid(row=1, column=1)
rules_entry = tk.Entry(root, width=40)
rules_entry.insert(0, "F:FF+[+F-F-F]-[-F+F+F]")
rules_entry.grid(row=1, column=2)

tk.Label(root, text="Angle").grid(row=2, column=1)
angle_entry = tk.Entry(root)
angle_entry.insert(0, "25")
angle_entry.grid(row=2, column=2)

tk.Label(root, text="Iterations").grid(row=3, column=1)
iter_entry = tk.Entry(root)
iter_entry.insert(0, "4")
iter_entry.grid(row=3, column=2)

tk.Button(root, text="Generate", command=generate).grid(row=4, column=2)

root.mainloop()
