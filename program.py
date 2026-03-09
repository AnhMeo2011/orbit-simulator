import pygame
from mymath import Vector2

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Orbit Simulator")
clock = pygame.time.Clock()

class Planet:
    def __init__(self, x, y, radius, color=(255, 255, 255)):
        self.position = Vector2(x, y)
        self.radius = radius
        self.velocity = Vector2(0, 0)
        self.acceleration = Vector2(0, 0)
        self.force = Vector2(0, 0)
        self.mass = 4/3 * 3.14 * radius**3
        self.color = color
    def apply_gravity(self, other):
        G = 6.67430e-11
        self.force = -G * (self.mass * other.mass) /((self.position - other.position).magnitude()**2) * (other.position - self.position).normalized()
        self.acceleration = self.force / self.mass
    def update(self, dt):
        self.velocity += self.acceleration * dt
        self.position += self.velocity * dt

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.position.x), int(self.position.y)), self.radius)

planet_group = []
def create_planet(x, y, radius, color=(255, 255, 255)):
    planet = Planet(x, y, radius, color)
    planet_group.append(planet)
    return planet
def update_planets(dt):
    for planet in planet_group:
        planet.update(dt)
def draw_planets(screen):
    for planet in planet_group:
        planet.draw(screen)
earth = create_planet(400, 300, 20, (0, 0, 255))
sun = create_planet(200, 300, 40, (255, 255, 0))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    update_planets(1/60)
    draw_planets(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()