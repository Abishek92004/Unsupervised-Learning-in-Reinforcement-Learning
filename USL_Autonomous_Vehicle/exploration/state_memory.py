# -*- coding: utf-8 -*-

class StateMemory:
    """
    Stores visited states for novelty computation.
    """

    def __init__(self):
        self.visited = set()

    def discretize(self, state, precision=1):
        """
        Convert continuous state to discrete representation.
        """
        x, y = state["position"]
        return (round(x, precision), round(y, precision))

    def is_new(self, state):
        """
        Check if state is new.
        """
        key = self.discretize(state)
        return key not in self.visited

    def add(self, state):
        """
        Add state to memory.
        """
        key = self.discretize(state)
        self.visited.add(key)

    def count(self):
        """
        Number of unique visited states.
        """
        return len(self.visited)
