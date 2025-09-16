import turtle

def dibujar_coche():
    t = turtle.Turtle()
    t.speed(3)
    # Carrocería
    t.penup()
    t.goto(-100, -20)
    t.pendown()
    t.fillcolor("blue")
    t.begin_fill()
    for _ in range(2):
        t.forward(200)
        t.left(90)
        t.forward(40)
        t.left(90)
    t.end_fill()
    # Techo
    t.penup()
    t.goto(-60, 20)
    t.pendown()
    t.fillcolor("lightblue")
    t.begin_fill()
    t.goto(-30, 60)
    t.goto(30, 60)
    t.goto(60, 20)
    t.goto(-60, 20)
    t.end_fill()
    # Ruedas
    for x in [-60, 60]:
        t.penup()
        t.goto(x, -20)
        t.pendown()
        t.fillcolor("black")
        t.begin_fill()
        t.circle(-20)
        t.end_fill()
    turtle.done()

dibujar_coche()