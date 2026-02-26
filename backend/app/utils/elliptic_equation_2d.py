import numpy as np

from app.models.elliptic2d_problem import Elliptic2DProblem

class Elliptic2DSolver:
    def __init__(self, problem: Elliptic2DProblem):
        self.Lx = problem.Lx
        self.Ly = problem.Ly
        self.M = problem.M
        self.a = problem.a
        self.left_bc = problem.left_bc_func
        self.right_bc = problem.right_bc_func
        self.bottom_bc = problem.bottom_bc_func
        self.top_bc = problem.top_bc_func
        self.f = problem.f_func
        
    def solve_elliptic_equation_2d(self):
        Lx = self.Lx
        Ly = self.Ly
        M = self.M
        k = self.a
        left_bc = self.left_bc
        right_bc = self.right_bc 
        bottom_bc = self.bottom_bc
        top_bc = self.top_bc
        f = self.f
        
        h = Lx/M
        x = np.linspace(0, Lx, M+1)
        y = np.linspace(0, Ly, M+1)
        u = np.zeros((M+1, M+1))
        
        u[0, :] = left_bc(y)
        u[-1, :] = right_bc(y)
        u[:, 0] = bottom_bc(x)
        u[:, -1] = top_bc(x)
        #for i in range(M+1):
        #    u[i][0] = left_bc(y[i])
        #    u[i][M] = right_bc(y[i])
        #for j in range(M+1):
        #    u[0][j] = bottom_bc(x[j])
        #    u[M][j] = top_bc(x[j])
        
        d = 0
        eps = 0.00001
        iter = 0
        v = 0
        while(True):
            for i in range(1, M):
                for j in range(1, M):
                    v = (u[i+1][j] + u[i-1][j] + u[i][j+1] + u[i][j-1])/4 + h*h*f(x[i], y[j])/(4*k)
                    d = np.abs(u[i][j] - v)
                    u[i][j] = v
            if(d < eps):
                break
            iter=iter+1

        return x, y, u

    def solve_elliptic_equation_2d_with_var_coeff(self):
        Lx = self.Lx
        Ly = self.Ly
        M = self.M
        k = self.a
        left_bc = self.left_bc
        right_bc = self.right_bc 
        bottom_bc = self.bottom_bc
        top_bc = self.top_bc
        f = self.f
        
        h = Lx/M
        x = np.linspace(0, Lx, M+1)
        y = np.linspace(0, Ly, M+1)
        u = np.zeros((M+1, M+1))
        
        u[0, :] = left_bc(y)
        u[-1, :] = right_bc(y)
        u[:, 0] = bottom_bc(x)
        u[:, -1] = top_bc(x)
        #for i in range(M+1):
        #    u[i][0] = left_bc(y[i])
        #    u[i][M] = right_bc(y[i])
        #for j in range(M+1):
        #    u[0][j] = bottom_bc(x[j])
        #    u[M][j] = top_bc(x[j])
        
        d = 0
        eps = 0.00001
        iter = 0
        v = 0
        while(True):
            for i in range(1, M):
                for j in range(1, M):
                    v = ((k(x[i+1], y[j]) + k(x[i], y[j]))*u[i+1][j] + (k(x[i], y[j]) + k(x[i-1], y[j]))*u[i-1][j] + (k(x[i], y[j+1]) + k(x[i], y[j]))*u[i][j+1] + (k(x[i], y[j]) + k(x[i], y[j-1]))*u[i][j-1] + 2*f*h*h)/((k(x[i+1], y[j]) + k(x[i], y[j])) + (k(x[i], y[j]) + k(x[i-1], y[j])) + (k(x[i], y[j+1]) + k(x[i], y[j])) + (k(x[i], y[j]) + k(x[i], y[j-1])))
                    d = np.abs(u[i][j] - v)
                    u[i][j] = v
            if(d < eps):
                break
            iter=iter+1

        return x, y, u
