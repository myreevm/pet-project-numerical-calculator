import numpy as np

from app.models.hyperbolic1d_problem import Hyperbolic1DProblem

class Hyperbolic1DSolver:
    def __init__(self, problem: Hyperbolic1DProblem):
        self.T = problem.T
        self.L = problem.L
        self.N = problem.N
        self.M = problem.M
        self.a = problem.a
        self.init_cond = problem.init_cond_func
        self.init_velocity = problem.init_velocity_func
        self.left_bc = problem.left_bc_func
        self.right_bc = problem.right_bc_func
        self.f = problem.f_func
    
    def solve_hyperbolic_equation_explicit(self):
        T = self.T
        L = self.L
        N = self.N
        M = self.M
        a = self.a
        init_cond = self.init_cond
        initial_velocity = self.init_velocity
        left_bc = self.left_bc
        right_bc = self.right_bc
        f = self.f
        
        tau = T/N
        h = L/M
        t = np.linspace(0, T, N+1)
        x = np.linspace(0, L, M+1)
        
        u = np.zeros((N+1, M+1))
        u[0, :] = init_cond(x)
        u[1, 1:M] = (
            u[0, 1:M]
            + tau * initial_velocity(x[1:M])
            + 0.5 * (a * tau / h) ** 2 * (u[0, 2:M+1] - 2*u[0, 1:M] + u[0, 0:M-1])
        )

        u[:, 0] = left_bc(t)
        u[:, -1] = right_bc(t)

        if a * tau / h > 1:
            raise ValueError("Условие устойчивости не выполнено для явной схемы")
        for i in range(1, N):
            for j in range(1, M):
                #u[i+1, j] = u[i, j] + a * tau / h**2 * (u[i, j+1] - 2*u[i, j] + u[i, j-1])
                u[i+1, j] = 2 * u[i, j] - u[i-1, j] + (a * tau / h) ** 2 * (u[i, j+1] - 2*u[i, j] + u[i, j-1]) + tau*f(x[j], t[i])

        return x, u