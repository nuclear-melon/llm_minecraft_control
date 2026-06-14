from graph_builder import *

class planner:
    def __init__(self):
        self.kg = HDKGBuilder()

    def plan(self, goal):
        plan = self.kg.get_execution_plan(goal)
        return plan