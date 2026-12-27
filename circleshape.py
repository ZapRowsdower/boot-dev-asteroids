import pygame

class CircleShape(pygame.sprite.Sprite):
    # A class attribute. It is shared by all instances of this class, like a `static` prop in JS/Java
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            # `*` in python is not a pointer but rather is tuple/array unpacking. 
            # Similar to JS spread operator: `...`
            # python uses `*` for iterables and `**` for dicts
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x,y)
        self.velocity = pygame.Vector2(0,0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        pass

    def update(self, dt: float) -> None:
        pass

    def collides_with(self, other: "CircleShape"):
        r1 = self.radius
        r2 = other.radius
        distance = self.position.distance_to(other.position)
        return distance <= (r1 + r2)