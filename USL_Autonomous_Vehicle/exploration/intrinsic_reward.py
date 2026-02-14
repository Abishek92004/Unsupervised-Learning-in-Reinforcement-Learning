# -*- coding: utf-8 -*-

class IntrinsicReward:
    """
    Curiosity-based intrinsic reward.
    """

    def __init__(self, novelty_reward=1.0, repeat_penalty=0.0):
        self.novelty_reward = novelty_reward
        self.repeat_penalty = repeat_penalty

    def compute(self, is_new_state):
        """
        Return intrinsic reward.
        """
        if is_new_state:
            return self.novelty_reward
        else:
            return self.repeat_penalty
