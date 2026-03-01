import pygame


# base class for game objects (inherited from pygames Sprite)
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers) # type: ignore
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # override in subclass
        pass

    def update(self, dt):
        # override in subclass
        pass

    def collides_with(self, other):
        if self.position.distance_to(other.position) <= self.radius + other.radius:
            return True
        else: 
            return False
