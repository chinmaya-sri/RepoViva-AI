
import math
from datetime import datetime


class ProjectAnalyzer:

    def __init__(self, project_name):
        self.project_name = project_name

    def calculate_score(self, value):
        return math.sqrt(value)


def greet_user(name):
    return f"Welcome, {name}!"


def get_current_time():
    return datetime.now()

