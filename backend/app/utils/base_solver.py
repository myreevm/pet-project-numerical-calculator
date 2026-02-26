from . import *

from app.models import Parabolic1DProblem, Parabolic2DProblem

class SolverFactory:
    @staticmethod
    def create(problem):
        if isinstance(problem, Parabolic2DProblem):
            return Parabolic2DSolver(problem)
        elif isinstance(problem, Parabolic1DProblem):
            return Parabolic1DSolver(problem)
        else:
            raise ValueError("Неизвестный тип задачи")

    