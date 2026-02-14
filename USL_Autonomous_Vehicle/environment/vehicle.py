# -*- coding: utf-8 -*-

import math


class Vehicle:
    """
    Simple vehicle dynamics model.
    """

    def __init__(self, x=0, y=0, speed=1.0, heading=90.0):
        """
        Initialize vehicle state.

        x, y     : position
        speed    : units per step
        heading  : direction in degrees (90 = forward)
        """
        self.x = x
        self.y = y
        self.speed = speed
        self.heading = heading

    def accelerate(self, delta_speed):
        """
        Increase or decrease speed.
        """
        self.speed = max(0.0, self.speed + delta_speed)

    def steer(self, delta_angle):
        """
        Change heading angle.
        """
        self.heading = (self.heading + delta_angle) % 360

    def move(self):
        """
        Move vehicle based on speed and heading.
        """
        rad = math.radians(self.heading)
        dx = self.speed * math.cos(rad)
        dy = self.speed * math.sin(rad)

        self.x += dx
        self.y += dy

    def get_position(self):
        """
        Return current position.
        """
        return (round(self.x, 2), round(self.y, 2))
