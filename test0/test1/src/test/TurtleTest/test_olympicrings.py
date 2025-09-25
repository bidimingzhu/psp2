import turtle as t

t.speed(0.5)
t.hideturtle()

t.pensize(9)
t.color("black")
t.circle(75)

t.penup()
t.goto(-170,0)
t.pendown()
t.color("blue")
t.circle(75)

t.penup()
t.goto(170,0)
t.pendown()
t.color("red")
t.circle(75)

t.penup()
t.goto(-85,-75)
t.pendown()
t.color("yellow")
t.circle(75)

t.penup()
t.goto(85,-75)
t.pendown()
t.color("green")
t.circle(75)


t.penup()
t.goto(-100,180)
t.pendown()
t.write('北京 2008',font=('kaiti',32))

t.done()