import numpy as np

from app.models.ode1_problem import Ode1Problem

class Ode1Solver:
    def __init__(self, problem: Ode1Problem):
        self.L = problem.L
        self.M = problem.M
        self.a = problem.a
        self.init_cond = problem.init_cond
        self.f = problem.f_func
        
    def euler(self):
        L = self.L
        M = self.M
        init_cond = self.init_cond
        a = self.a
        f = self.f
        
        h = L/M
        x = np.linspace(0, L, M+1)
        
        u = np.zeros((M+1))
        u[0] = init_cond
        
        for i in range(M):
            u[i+1] = u[i] + h * f(x[i]) / a
        return x, u

    def symmetric_euler(self):
        L = self.L
        M = self.M
        init_cond = self.init_cond
        a = self.a
        f = self.f
        
        h = L/M
        x = np.linspace(0, L, M+1)
        
        u = np.zeros((M+1))
        u[0] = init_cond
        
        for i in range(M):
            u[i+1] = u[i] + h * f(x[i])/a
            u[i+1] = u[i] + 0.5 * h * (f(x[i]) + f(x[i+1]))/a
        return x, u