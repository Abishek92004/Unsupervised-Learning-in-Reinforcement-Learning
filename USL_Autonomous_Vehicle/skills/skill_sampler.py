# -*- coding: utf-8 -*-

import random


class SkillSampler:
    """
    Samples latent skills z.
    """

    def __init__(self, num_skills=3):
        self.num_skills = num_skills

    def sample(self):
        """
        Sample a skill id.
        """
        return random.randint(0, self.num_skills - 1)
