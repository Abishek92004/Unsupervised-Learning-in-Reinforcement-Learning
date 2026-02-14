# -*- coding: utf-8 -*-

class SkillPolicy:
    """
    Maps skill z to a driving behavior.
    """

    def __init__(self):
        pass

    def get_action(self, skill_z, step_count):
        """
        Return action based on skill.
        """

        # Skill 0: Straight, stable driving
        if skill_z == 0:
            return "forward"

        # Skill 1: Aggressive lane changing
        elif skill_z == 1:
            if step_count % 2 == 0:
                return "left"
            else:
                return "right"

        # Skill 2: Speed-focused driving
        elif skill_z == 2:
            if step_count % 3 == 0:
                return "accelerate"
            else:
                return "forward"

        # fallback
        return "forward"
