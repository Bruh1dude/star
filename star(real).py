import py5
import random

NUM_STARS = 600
speed = 10

class Star:
    def __init__(self):
        self.x = random.uniform(-py5.width, py5.width)
        self.y = random.uniform(-py5.height, py5.height)
        self.z = random.uniform(0, py5.width)
        self.pz = self.z  

    def update(self):
        self.pz = self.z
        self.z -= speed
        
        if self.z < 1:
            self.z = py5.width
            self.x = random.uniform(-py5.width, py5.width)
            self.y = random.uniform(-py5.height, py5.height)
            self.pz = self.z

    def display(self):
        py5.fill(255)
        py5.no_stroke()

        sx = py5.remap(self.x / self.z, 0, 1, 0, py5.width)
        sy = py5.remap(self.y / self.z, 0, 1, 0, py5.height)

        r = py5.remap(self.z, 0, py5.width, 8, 0)
        py5.circle(sx, sy, r)

        px = py5.remap(self.x / self.pz, 0, 1, 0, py5.width)
        py5.stroke(255, 150) 
        py5.stroke_weight(r / 2)
        py5.line(px, py5.remap(self.y / self.pz, 0, 1, 0, py5.height), sx, sy)

stars = []

def setup():
    py5.size(800, 800)
    for i in range(NUM_STARS):
        stars.append(Star())

def draw():
    global speed
    py5.background(0)

    py5.translate(py5.width / 2, py5.height / 2)

    speed = py5.remap(py5.mouse_x, 0, py5.width, 0, 50)
    
    for star in stars:
        star.update()
        star.display()


py5.run_sketch()