import sys
from dataclasses import dataclass
from math import pi, sqrt

SUN = 4 * pi * pi
YEAR = 365.24

@dataclass
class Body:
    x: float
    y: float
    z: float
    vx: float
    vy: float
    vz: float
    mass: float

bodies = [Body(x, y, z, vx * YEAR, vy * YEAR, vz * YEAR, mass * SUN) for x, y, z, vx, vy, vz, mass in [
    (0, 0, 0, 0, 0, 0, 1),
    (4.84143144246472090e+00, -1.16032004402742839e+00, -1.03622044471123109e-01, 1.66007664274403694e-03, 7.69901118419740425e-03, -6.90460016972063023e-05, 9.54791938424326609e-04),
    (8.34336671824457987e+00, 4.12479856412430479e+00, -4.03523417114321381e-01, -2.76742510726862411e-03, 4.99852801234917238e-03, 2.30417297573763929e-05, 2.85885980666130812e-04),
    (1.28943695621391310e+01, -1.51111514016986312e+01, -2.23307578892655734e-01, 2.96460137564761618e-03, 2.37847173959480950e-03, -2.96589568540237556e-05, 4.36624404335156298e-05),
    (1.53796971148509165e+01, -2.59193146099879641e+01, 1.79258772950371181e-01, 2.68067772490389322e-03, 1.62824170038242295e-03, -9.51592254519715870e-05, 5.15138902046611451e-05),
]]

def apart(a, b):
    return sqrt((a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2)

def energy():
    e = 0
    for i, b in enumerate(bodies):
        e += 0.5 * b.mass * (b.vx * b.vx + b.vy * b.vy + b.vz * b.vz)
        for o in bodies[i + 1:]:
            e -= b.mass * o.mass / apart(b, o)
    return e

def step(dt):
    for i, b in enumerate(bodies):
        for o in bodies[i + 1:]:
            x = b.x - o.x
            y = b.y - o.y
            z = b.z - o.z
            m = dt / apart(b, o) ** 3
            b.vx -= x * o.mass * m
            b.vy -= y * o.mass * m
            b.vz -= z * o.mass * m
            o.vx += x * b.mass * m
            o.vy += y * b.mass * m
            o.vz += z * b.mass * m
    for b in bodies:
        b.x += b.vx * dt
        b.y += b.vy * dt
        b.z += b.vz * dt

sun = bodies[0]
sun.vx = -sum(b.vx * b.mass for b in bodies) / SUN
sun.vy = -sum(b.vy * b.mass for b in bodies) / SUN
sun.vz = -sum(b.vz * b.mass for b in bodies) / SUN
print(f"{energy():.9f}")
for _ in range(int(sys.argv[1])):
    step(0.01)
print(f"{energy():.9f}")
