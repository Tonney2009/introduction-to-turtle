import turtle
t = turtle.Turtle()

for _ in range(3):
    t.backward(100)
    t.right(120)


t.penup()
t.right(90)
t.backward(50) 
t.right(90)
t.pendown()

for _ in range(3):
    t.forward(100)
    t.left(120)

turtle.done()
    
