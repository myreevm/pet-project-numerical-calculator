import numpy as np
import time

from app.models.integral1d_problem import Integral1DProblem

class Integral1DSolver:
    def __init__(self, problem: Integral1DProblem):
        self.a = problem.a
        self.b = problem.b
        self.n = problem.n
        self.f = problem.f_func
        
    def left_rectangle_method(self):
        a = self.a
        b = self.b
        n = self.n
        f = self.f
        x = np.linspace(a, b, n + 1)
        h = (b - a) / n
        sum = 0
        start_time = time.time()
        for i in range(n):
            sum = sum + f(x[i])
        sum = sum*h
        end_time = time.time() - start_time
        return sum, end_time

    def middle_rectangle_method(self):
        a = self.a
        b = self.b
        n = self.n
        f = self.f
        x = np.linspace(a, b, n + 1)
        h = (b - a) / n
        sum = 0
        start_time = time.time()
        for i in range(n):
            sum = sum + f((x[i] + x[i+1])/2)
        sum = sum*h
        end_time = time.time() - start_time
        return sum, end_time

    def right_rectangle_method(self):
        a = self.a
        b = self.b
        n = self.n
        f = self.f
        x = np.linspace(a, b, n + 1)
        h = (b - a) / n
        sum = 0
        start_time = time.time()
        for i in range(1, n+1):
            sum = sum + f(x[i])
        sum = sum*h
        end_time = time.time() - start_time
        return sum, end_time

    def trapezoid_method(self):
        a = self.a
        b = self.b
        n = self.n
        f = self.f
        x = np.linspace(a, b, n + 1)
        h = (b - a) / n
        sum = 0
        start_time = time.time()
        for i in range(1, n):
            sum = sum + f(x[i])
        sum = h*((f(x[0]) + f(x[n]))/2 + sum)
        end_time = time.time() - start_time
        return sum, end_time

    def simpson_method(self):
        a = self.a
        b = self.b
        n = self.n
        f = self.f
        if n % 2 != 0:
            raise ValueError("n должно быть четным для метода Симпсона")
        x = np.linspace(a, b, n + 1)
        h = (b - a) / n
        sum1 = 0
        start_time = time.time()
        for i in range(1, n//2 + 1):
            sum1 = sum1 + f(x[2*i])
        sum2 = 0
        for i in range(1, n//2):
            sum2 = sum2 + f(x[2*i - 1])
        sum = h/3*(f(x[0]) + 2*sum1 + 4*sum2 + f(x[n]))
        end_time = time.time() - start_time
        return sum, end_time
