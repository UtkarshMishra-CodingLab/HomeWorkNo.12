import turtle
turtle.Screen().setup(400,600)
turtle.Screen().bgcolor("Camoflauge")
pen = turtle.Turtle()
side = 4
sidelength = int(input("Enter a sidelength amount: 50, 80 or 100 : "))
angle = 360/side
for i in range(side):
    pen.forward(sidelength)
    pen.right(angle)

turtle.done()