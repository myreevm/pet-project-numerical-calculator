# utils/elliptic_equation.py
import numpy as np

from app.models.elliptic1d_problem import Elliptic1DProblem

class Elliptic1DSolver:
    def __init__(self, problem: Elliptic1DProblem):
        self.L = problem.L
        self.M = problem.M
        self.a = problem.a
        self.left_bc = problem.left_bc
        self.right_bc = problem.right_bc
        self.f = problem.f_func
        
    def make_matrix(M, a, h):
        # Собираем (M-1)x(M-1) трёхдиагональную матрицу для внутренних узлов
        n = M - 1
        A = np.zeros((n, n))
        for i in range(n):
            A[i, i] = 2*a
            if i > 0:
                A[i, i-1] = -a
            if i < n-1:
                A[i, i+1] = -a
        A = A / (h**2)
        return A

    def solve_elliptic_equation(self):
        L = self.L
        M = self.M
        a = self.a
        left_bc = self.left_bc
        right_bc = self.right_bc
        f = self.f
        
        x = np.linspace(0, L, M+1)
        h = L / M

        # матрица для внутренних узлов (i=1..M-1)
        #A = make_matrix(M, a, h)
        n = M - 1
        A = np.zeros((n, n))
        for i in range(n):
            A[i, i] = 2*a
            if i > 0:
                A[i, i-1] = -a
            if i < n-1:
                A[i, i+1] = -a
        A = A / (h**2)

        # правый член на внутренних узлах
        fvals = np.asarray(f(x))
        if fvals.shape[0] != x.shape[0]:
            raise ValueError("f_callable должен возвращать значения для всех узлов (len = M+1)")

        b = fvals[1:-1].copy()

        # учёт Дирихле на концах
        b[0] += left_bc / (h**2)
        b[-1] += right_bc / (h**2)

        # решение системы
        u_interior = np.linalg.solve(A, b)

        u = np.zeros_like(x)
        u[0] = left_bc
        u[-1] = right_bc
        u[1:-1] = u_interior

        return x, u
