import pygame
from mymath import Vector2
import pygame

import pygame
import math

class GameObject(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.base_image = pygame.Surface((32, 32), pygame.SRCALPHA)
        pygame.draw.circle(self.base_image, (255, 255, 255), (16, 16), 16)
        
        self.image = self.base_image.copy()
        self.rect = self.image.get_rect(center=(x, y))
        
        self._x = float(x)
        self._y = float(y)
        self.hspeed = 0.0
        self.vspeed = 0.0
        
        self._image_scale = 1.0
        self._image_angle = 0.0
        self._image_color = (255, 255, 255)

    @property
    def x(self): return self._x
    @x.setter
    def x(self, value):
        self._x = value
        self.rect.centerx = int(self._x)

    @property
    def y(self): return self._y
    @y.setter
    def y(self, value):
        self._y = value
        self.rect.centery = int(self._y)

    @property
    def image_scale(self): return self._image_scale
    @image_scale.setter
    def image_scale(self, value):
        self._image_scale = value
        self._apply_transforms()

    @property
    def image_angle(self): return self._image_angle
    @image_angle.setter
    def image_angle(self, value):
        self._image_angle = value
        self._apply_transforms()

    @property
    def image_color(self): return self._image_color
    @image_color.setter
    def image_color(self, value):
        self._image_color = value
        self._apply_transforms()

    def _apply_transforms(self):
        new_image = pygame.transform.rotozoom(self.base_image, self._image_angle, self._image_scale)
        
        tinted_image = new_image.copy()
        tinted_image.fill(self._image_color, special_flags=pygame.BLEND_RGBA_MULT)
        
        self.image = tinted_image
        self.rect = self.image.get_rect(center=self.rect.center)

    def update(self):
        self.x += self.hspeed
        self.y += self.vspeed
        self.step()

    def step(self):
        pass

    def draw(self, surface):
        surface.blit(self.image, self.rect)