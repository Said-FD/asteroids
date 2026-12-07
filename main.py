import sys
import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from shot import Shot
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
  pygame.init()
  screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
  clock = pygame.time.Clock()
  dt = 0.0

  asteroids = pygame.sprite.Group()
  shots = pygame.sprite.Group()
  updatable = pygame.sprite.Group()
  drawable = pygame.sprite.Group()

  Shot.containers = (shots, updatable, drawable)
  Asteroid.containers = (asteroids, updatable, drawable)
  AsteroidField.containers = updatable
  Player.containers = (updatable, drawable)

  asteroid_field = AsteroidField()
  player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

  print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
  print(f"Screen width: {SCREEN_WIDTH}")
  print(f"Screen height: {SCREEN_HEIGHT}")

  while True:
    log_state()

    for event in pygame.event.get():
      if event.type == pygame.QUIT: return

    updatable.update(dt)

    for asteroid in asteroids:
      if asteroid.collides_with(player):
        log_event("player_hit")
        print("Game over!")
        sys.exit()

      for shot in shots:
        if asteroid.collides_with(shot):
          log_event("asteroid_shot")
          asteroid.split()
          shot.kill()

    screen.fill("black")

    for group in drawable:
      group.draw(screen)

    pygame.display.flip()

    # limit the framerate to 60 FPS
    dt = clock.tick(60) / 1000

if __name__ == "__main__":
  main()
