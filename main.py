import pygame
import math
from enum import Enum
import random


def chance(percent: float) -> bool:
    return random.random() < percent / 100

def add_tuple(a: tuple, b: tuple) -> tuple:
    return tuple(x + y for x, y in zip(a, b, strict=True))

def dist(a: tuple[int, int], b: tuple[int, int]) -> float:
    dx = a[0] - b[0]
    dy = a[1] - b[1]
    return math.sqrt(dx*dx + dy*dy)

class Direction(Enum):
    LEFT = 0
    RIGHT = 1
    UP = 2
    DOWN = 3

def get_angle(dir: Direction) -> float:
    match dir:
        case Direction.LEFT:
            return 0.0
        case Direction.RIGHT:
            return 180.0
        case Direction.UP:
            return -90.0
        case Direction.DOWN:
            return 90.0
        case _:
            return 0.0

def scale_image(img: pygame.Surface, factor: float) -> pygame.Surface:
    w = int(img.get_width() * factor)
    h = int(img.get_height() * factor)
    return pygame.transform.scale(img, (w, h))



pygame.init()

info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h

BG_COLOR = (12, 13, 61)

X = WIDTH/2
Y = HEIGHT/2


canvas = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("olm sim")

olm = pygame.image.load('olm.png')
olm = scale_image(olm, 0.25)

shrimp = pygame.image.load('shrimp.png')
shrimp = scale_image(shrimp, 0.1)

snail = pygame.image.load('snail.png')
snail = scale_image(snail, 0.1)

clock = pygame.time.Clock()

exit = False
t = 0
dir = Direction.LEFT

shrimp_spawned = False
shrimp_x = 0
shrimp_y = 0

snail_spawned = False
snail_x = 0
snail_y = 0

BUFFER = 50

SPAWN_BUFFER = 100

while not exit:
    t += 1

    # determine whether to spawn shrimp
    if not shrimp_spawned and chance(0.1):
        print("Spawning shrimp")
        shrimp_spawned = True
        shrimp_x = random.randint(0, WIDTH-SPAWN_BUFFER)
        shrimp_y = random.randint(0, HEIGHT-SPAWN_BUFFER)

    # determine whether to spawn snail
    if not snail_spawned and chance(0.1):
        print("Spawning snail")
        snail_spawned = True
        snail_x = random.randint(0, WIDTH-SPAWN_BUFFER)
        snail_y = random.randint(0, HEIGHT-SPAWN_BUFFER)

    # wave stuff
    offset = 10 * math.sin(0.001 * t)
    canvas.fill(add_tuple(BG_COLOR, (offset, offset, offset)))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True

    keys = pygame.key.get_pressed()

    # Check WASD keys
    if keys[pygame.K_w]:
        Y -= 1
        dir = Direction.UP
    if keys[pygame.K_a]:
        X -= 1
        dir = Direction.LEFT
    if keys[pygame.K_s]:
        Y += 1
        dir = Direction.DOWN
    if keys[pygame.K_d]:
        X += 1
        dir = Direction.RIGHT

    # clamp to border
    X = min(max(X, 0), WIDTH)
    Y = min(max(Y, 0), HEIGHT)

    olm_coords = (X, Y)
    angle = get_angle(dir)
    canvas.blit(pygame.transform.rotate(olm, angle), olm_coords)

    if shrimp_spawned:
        shrimp_coords = (shrimp_x, shrimp_y)
        dshrimp = dist(olm_coords, shrimp_coords)
        if dshrimp < BUFFER:
            shrimp_spawned = False
        else:
            canvas.blit(shrimp, shrimp_coords)

    if snail_spawned:
        snail_coords = (snail_x, snail_y)
        dsnail = dist(olm_coords, snail_coords)
        if dsnail < BUFFER:
            snail_spawned = False
        else:
            canvas.blit(snail, snail_coords)

    pygame.display.update()
