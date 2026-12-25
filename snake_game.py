import pygame as pg
from sys import exit
import random
pg.init()
rows = 25
columns = rows
tile_s = 25
gwidth, gheight = tile_s * columns, tile_s * rows
window = pg.display.set_mode((gwidth, gheight))
pg.display.set_caption("Nokia Snake Game")
clk = pg.time.Clock()
def get_random(limit):
    return random.randint(0, limit-1) * tile_s
food = pg.Rect(get_random(columns), get_random(rows), tile_s, tile_s)
snake = []
snake.append(pg.Rect(get_random(columns), get_random(rows), tile_s, tile_s))
snake_velocity = (0,0)
while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            exit()

    if event.type == pg.KEYDOWN:
        if event.key in (pg.K_UP, pg.K_w):
            snake_velocity = (0, -tile_s)
        elif event.key in (pg.K_DOWN, pg.K_s):
            snake_velocity = (0, tile_s)
        elif event.key in (pg.K_LEFT, pg.K_a):
            snake_velocity = (-tile_s, 0)
        elif event.key in (pg.K_RIGHT, pg.K_d):
            snake_velocity = (tile_s, 0)
    for i in range(len(snake)-1,0,-1):
        snake[i] = snake[i-1].copy()
    snake[0].move_ip(snake_velocity)
    if snake[0].center == food.center:
        snake.append(food)
        food = pg.Rect(get_random(columns), get_random(rows), tile_s, tile_s)
    if not window.get_rect().contains(snake[0]):
        snake.clear()
        snake.append(pg.Rect(get_random(columns), get_random(rows), tile_s, tile_s))
        food = pg.Rect(get_random(columns), get_random(rows), tile_s, tile_s)

    window.fill("black")
    pg.draw.rect(window, "red", food)
    for snake_part in snake:
        pg.draw.rect(window, "green", snake_part)
    pg.display.update()
    clk.tick(10)

