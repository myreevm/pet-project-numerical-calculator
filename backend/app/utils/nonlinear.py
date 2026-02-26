import numpy as np
import time

from app.models.nonlinear_equation_problem import NonlinearEquationProblem

class NonlinearEquationSolver:
    def __init__(self, problem: NonlinearEquationProblem):
        self.eps = problem.eps
        self.x0 = problem.x0
        self.f = problem.f_func
        
    def solve_nonlinear_equation(self): # метод простых итераций для нелин уравн
        eps = self.eps
        x0 = self.x0
        f = self.f
        #eps = 0.0000001
        #x0 = 2
        xk = f(x0)
        iter = 0
        start_time = time.time()
        while (np.abs(xk - x0) > eps):
            x0 = xk
            xk = f(x0)
            
            if not np.isfinite(xk):
                raise ValueError(f"Метод расходится на итерации {iter}")
            
            iter = iter + 1
            if(iter >= 10000):
                break
        end_time = time.time() - start_time
        return xk, iter, end_time
