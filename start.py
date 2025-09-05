import turtle as t
import math as m
import time
import pyautogui
import subprocess
import threading

l = int(input("cube lens: "))
x, y, z = 0, 0, 0
a = m.radians(30)
t.speed(0)
t.hideturtle()
t.pensize(2)


def v3(x, y, z):
    sx = m.cos(a) * x - m.cos(a) * y
    sy = m.sin(a) * x + m.sin(a) * y - z
    return sx, sy


def rotate_y(px, py, pz, angle):
    rx = px * m.cos(angle) + pz * m.sin(angle)
    rz = -px * m.sin(angle) + pz * m.cos(angle)
    return rx, py, rz
def rotate_x(px, py, pz, angle):
    ry = py * m.cos(angle) - pz * m.sin(angle)
    rz = py * m.sin(angle) + pz * m.cos(angle)
    return px, ry, rz
def rotate_z(px, py, pz, angle):
    rx = px * m.cos(angle) - py * m.sin(angle)
    ry = px * m.sin(angle) + py * m.cos(angle)
    return rx, ry, pz


    

def point(x, y, z):
    sx, sy = v3(x, y, z)
    t.penup()
    t.goto(sx, sy)
    t.pendown()
    t.dot(6, "blue")


def edge(p1, p2):
    sx1, sy1 = v3(*p1)
    sx2, sy2 = v3(*p2)
    t.penup()
    t.goto(sx1, sy1)
    t.pendown()
    t.goto(sx2, sy2)


def cube_spin(l):

    base = [
        (x,     y,     z),
        (x + l, y,     z),
        (x + l, y + l, z),
        (x,     y + l, z),
        (x,     y,     z + l),
        (x + l, y,     z + l),
        (x + l, y + l, z + l),
        (x,     y + l, z + l)
    ]

    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7)
    ]

    angle_x =0
    angle_y =0
    angle_z =0
    center_x = 960
    center_y = 540
    

    

    prev_pos = pyautogui.position()
    while True:
        t.clear()
        
        rotated = [rotate_y(px - l/2, py - l/2, pz - l/2, angle_y) for (px, py, pz) in base]
        rotated = [rotate_z(px - l/2, py - l/2, pz - l/2, angle_z) for (px, py, pz) in base]
        rotated = [rotate_x(px, py, pz, angle_x) for (px, py, pz) in rotated]
        rotated = [(px + l/2, py + l/2, pz + l/2) for (px, py, pz) in rotated]

        t.tracer(0)

        for pt in rotated:
            point(*pt)

        for a, b in edges:
            edge(rotated[a], rotated[b])
        
        angle_x +=0.1
        angle_y +=0.1
        angle_z +=0.1


            

            
        
        

       

        
        #print("x:",angle_x,"y:",angle_y,"z:",angle_z)
        t.update()
        time.sleep(0.05)

cube_spin(l)
