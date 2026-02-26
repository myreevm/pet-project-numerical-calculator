import numpy as np

from app.models.parabolic1d_problem import Parabolic1DProblem

class Parabolic1DSolver:
    def __init__(self, problem: Parabolic1DProblem):
        self.T = problem.T
        self.L = problem.L
        self.N = problem.N
        self.M = problem.M
        self.a = problem.a
        self.init_cond = problem.init_cond_func
        self.left_bc = problem.left_bc_func
        self.right_bc = problem.right_bc_func
        self.f = problem.f_func
        
    def solve_parabolic_equation_explicit(self):
        T = self.T
        L = self.L
        N = self.N
        M = self.M
        a = self.a
        f = self.f
        init_cond = self.init_cond
        left_bc = self.left_bc
        right_bc = self.right_bc 
        
        tau = T/N
        h = L/M
        t = np.linspace(0, T, N+1)
        x = np.linspace(0, L, M+1)
        
        u = np.zeros((N+1, M+1))
        u[0, :] = init_cond(x)
        u[:, 0] = left_bc(t)
        u[:, -1] = right_bc(t)

        if a * tau / h**2 > 0.5:
            raise ValueError("Условие устойчивости не выполнено для явной схемы.")
        else:
            for i in range(N):
                for j in range(1, M):
                    u[i+1, j] = u[i, j] + a * tau / h**2 * (u[i, j+1] - 2*u[i, j] + u[i, j-1]) + tau*f(x[j], t[i])
        return x, u

    def solve_parabolic_equation_implicit(self):
        T = self.T
        L = self.L
        N = self.N
        M = self.M
        a = self.a
        f = self.f
        init_cond = self.init_cond
        left_bc = self.left_bc
        right_bc = self.right_bc
        
        tau = T/N
        h = L/M
        t = np.linspace(0, T, N+1)
        x = np.linspace(0, L, M+1)
        
        u = np.zeros((N+1, M+1))
        u[0, :] = init_cond(x)
        u[:, 0] = left_bc(t)
        u[:, -1] = right_bc(t)


        A = -a / h**2
        B = 1/tau + 2*a / h**2
        C = -a / h**2

        xi = np.zeros((M+1))
        eta = np.zeros((M+1))
        xi[1] = 0
        for i in range(N):
            eta[1] = left_bc(t[i])
            for j in range(1, M):
                xi[j+1] = -C / (A*xi[j] + B)
                eta[j+1] = (u[i][j]/tau + f(x[j], t[i]) - A*eta[j]) / (A*xi[j] + B)
                
            u[i+1][M] = right_bc(t[i])
            for j in range(M-1, -1, -1):
                u[i+1][j] = xi[j+1] * u[i+1][j+1] + eta[j+1]
        
        u[0, :] = init_cond(x)
        u[:, 0] = left_bc(t)
        u[:, -1] = right_bc(t)
        
        return x, u

    def solve_parabolic_equation_crank_nikolson(self):
        
        T = self.T
        L = self.L
        N = self.N
        M = self.M
        a = self.a
        f = self.f
        init_cond = self.init_cond
        left_bc = self.left_bc
        right_bc = self.right_bc
        
        
        tau = T/N
        h = L/M
        t = np.linspace(0, T, N+1)
        x = np.linspace(0, L, M+1)
        
        u = np.zeros((N+1, M+1))
        u[0, :] = init_cond(x)
        u[:, 0] = left_bc(t)
        u[:, -1] = right_bc(t)

        r = tau/h**2
        A = -a*r/2
        B = 1 + a*r
        C = -a*r/2

        xi = np.zeros((M+1))
        eta = np.zeros((M+1))
        xi[1] = 0
        for j in range(N):
            eta[1] = 0
            for i in range(1, M):
                xi[i+1] = -C / (a*xi[i] + B)
                if(j==0):
                    eta[i+1] = (r/2*u[0][i+1] + (1-r)*u[0][i] + r/2*u[0][i-1] + f(x[i], t[j]) - A*eta[i]) / (A*xi[i] + B)
                if(j>0):
                    eta[i+1] = (r/2*u[j][i+1] + (1-r)*u[j][i] + r/2*u[j][i-1] + f(x[i], t[j]) - A*eta[i]) / (A*xi[i] + B)

            u[j+1][M] = 0
            for i in range(M-1, -1, -1):
                u[j+1][i] = xi[i+1] * u[j+1][i+1] + eta[i+1]
        
        u[0, :] = init_cond(x)
        u[:, 0] = left_bc(t)
        u[:, -1] = right_bc(t)
        
        return x, u
