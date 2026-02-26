import numpy as np

from app.models.derivative1d_problem import Derivative1DProblem

class Derivative1DSolver:
    def __init__(self, problem: Derivative1DProblem):
        self.x = problem.x
        self.h = problem.h
        self.f = problem.f_func

    def left_derivative(self):
        x = self.x
        h = self.h
        f = self.f
        return (f(x) - f(x - h)) / (h)

    def central_derivative(self):
        x = self.x
        h = self.h
        f = self.f
        return (f(x + h) - f(x - h)) / (2 * h)

    def right_derivative(self):
        x = self.x
        h = self.h
        f = self.f
        return (f(x + h) - f(x)) / (h)

    def second_derivative(self):
        x = self.x
        h = self.h
        f = self.f
        return (f(x + h) - 2 * f(x) + f(x - h)) / (h ** 2)
