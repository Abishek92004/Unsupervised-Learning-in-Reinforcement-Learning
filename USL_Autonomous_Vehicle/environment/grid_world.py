# -*- coding: utf-8 -*-

from environment.vehicle import Vehicle


class GridWorld:
    """
    Lightweight autonomous driving environment.
    Integrates vehicle dynamics with road boundaries.
    """

    def __init__(self, width=20, height=40):
        self.width = width
        self.height = height
        self.reset()

    def reset(self):
        """
        Reset environment and vehicle to safe initial state.
        """
        self.vehicle = Vehicle(
            x=self.width // 2,
            y=0,
            speed=1.0,
            heading=90.0
        )
        return self.get_state()

    def get_state(self):
        """
        State representation of the environment.
        """
        return {
            "position": self.vehicle.get_position(),
            "speed": round(self.vehicle.speed, 2),
            "heading": round(self.vehicle.heading, 2)
        }

    def step(self, action):
        """
        Apply high-level driving action.
        """

        # Map actions to vehicle controls
        if action == "accelerate":
            self.vehicle.accelerate(0.5)
        elif action == "brake":
            self.vehicle.accelerate(-0.5)
        elif action == "left":
            self.vehicle.steer(10)
        elif action == "right":
            self.vehicle.steer(-10)
        elif action == "forward":
            pass  # keep current speed and heading

        # Move vehicle
        self.vehicle.move()

        # Enforce road boundaries (safety constraint)
        self.vehicle.x = max(0, min(self.vehicle.x, self.width - 1))
        self.vehicle.y = max(0, min(self.vehicle.y, self.height - 1))

        return self.get_state()
