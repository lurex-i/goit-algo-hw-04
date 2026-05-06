import turtle

def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_curve(order, bones, size=1000):
    window = turtle.Screen()
    window.bgcolor("white")

    ang = 360 / bones
    size /= bones
    t = turtle.Turtle()
    t.speed(0)  
    t.penup()
    t.goto(-size / 2, 0)
    t.pendown()

    for _ in range(bones):
        koch_curve(t, order, size)
        t.right(ang)

    window.mainloop()

if __name__ == "__main__":
    try:
        bones = int(input("Вкажіть кількість ребер сніжинки Коха (3-10): "))
        if bones < 3:
            bones = 3
    except:
        bones = 3

    try:
        ranks = int(input("Вкажіть вкладеність сніжинки Коха (2 - 5): "))
        if ranks < 2:
            bones = 2
    except:
        ranks = 3

    draw_koch_curve(ranks, bones)