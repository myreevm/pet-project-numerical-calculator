import numpy as np
from app.models.parabolic2d_problem import Parabolic2DProblem

class Parabolic2DSolver:
    def __init__(self, problem: Parabolic2DProblem):
        self.T = problem.T
        self.Lx = problem.Lx
        self.Ly = problem.Ly
        self.N = problem.N
        self.Mx = problem.Mx
        self.My = problem.My
        self.a = problem.a
        self.init_cond = problem.init_cond_func
        self.left_bc = problem.left_bc_func
        self.right_bc = problem.right_bc_func
        self.bottom_bc = problem.bottom_bc_func
        self.top_bc = problem.top_bc_func
        self.f = problem.f_func
        
    def solve_parabolic_equation_2d_explicit(self):
        T = self.T
        Lx = self.Lx
        Ly = self.Ly
        N = self.N
        Mx = self.Mx
        My = self.My
        a = self.a
        f = self.f
        init_cond = self.init_cond
        left_bc = self.left_bc
        right_bc = self.right_bc
        bottom_bc = self.bottom_bc
        top_bc = self.top_bc
        
        tau = T/N
        h1 = Lx/Mx
        h2 = Ly/My

        mu1 = a*tau/(h1*h1)
        mu2 = a*tau/(h2*h2)

        if(mu1+mu2 > 1/2):
            raise ValueError("Условие устойчивости не выполнено для явной схемы.")
        else:
            #print("Условие устойчивости выполняется")
            #print(str(mu1+mu2)+" <= 0.5")
            t = np.linspace(0, T, N+1)
            x = np.linspace(0, Lx, Mx+1)
            y = np.linspace(0, Ly, My+1)
            u = np.zeros((N+1, Mx+1, My+1))

            #for i in range(M1+1): # нач условие
            #    for j in range(M2+1):
            #        u[0][i][j] = init_cond(x, y)
            u[0, :, :] = init_cond(x, y)
            left = 0
            right = 0
            top = 0
            bottom = 0

            u[:, 0, :] = left_bc(y, t)
            u[:, -1, :] = right_bc(y, t)
            u[:, :, 0] = bottom_bc(x, t)
            u[:, :, -1] = top_bc(x, t)
            #for j in range(M2+1):              # граничное условие слева
            #    for k in range(N+1):
            #        u[k][0][j] = left_bc(y, t)
            #for j in range(M2+1):              # граничное условие справа
            #    for k in range(N+1):
            #        u[k][M1][j] = right_bc(y, t)
            #for i in range(M1+1):              # граничное условие снизу и сверху
            #    for k in range(N+1):
            #        u[k, i, 0] = bottom_bc(x, t)
            #        u[k, i, M2] = top_bc(x, t)
            
            for k in range(N):
                for i in range(1, Mx):
                    for j in range(1, My):
                        u[k+1][i][j] = u[k][i][j] + mu1*(u[k][i+1][j] - 2*u[k][i][j] + u[k][i-1][j]) + mu2*(u[k][i][j+1] - 2*u[k][i][j] + u[k][i][j-1]) + tau*f(x[i], y[j], t[k])
        return u

    def solve_parabolic_equation_2d_ADI(self):
        T = self.T
        Lx = self.Lx
        Ly = self.Ly
        N = self.N
        Mx = self.Mx
        My = self.My
        a = self.a
        f = self.f
        init_cond = self.init_cond
        left_bc = self.left_bc
        right_bc = self.right_bc
        bottom_bc = self.bottom_bc
        top_bc = self.top_bc
        
        tau = T/N
        h1 = Lx/Mx
        h2 = Ly/My
        a = 1 # коэффициент теплопроводности

        t = np.linspace(0, T, N+1)
        x = np.linspace(0, Lx, Mx+1)
        y = np.linspace(0, Ly, My+1)
        u = np.zeros((N+1, Mx+1, My+1))

        #for i in range(M1+1): # нач условие
        #    for j in range(M2+1):
        #        u[0][i][j] = init_cond(x, y)
            
        left = 0
        right = 0
        top = 0
        bottom = 0
        
        u[0, :, :] = init_cond(x, y)

        u[:, 0, :] = left_bc(y, t)
        u[:, -1, :] = right_bc(y, t)
        u[:, :, 0] = bottom_bc(x, t)
        u[:, :, -1] = top_bc(x, t)
        #val = f(x[0], y[0], t[0])
        #print(type(val), np.shape(val))
        #for j in range(M2+1):              # граничное условие слева
        #    for k in range(N+1):
        #        u[k][0][j] = left_bc(y, t)

        #for j in range(M2+1):              # граничное условие справа
        #    for k in range(N+1):
        #        u[k][M1][j] = right_bc(y, t)
        #for i in range(M1+1):              # граничное условие снизу и сверху
        #    for k in range(N+1):
        #        u[k][i][0] = bottom_bc(x, t)
        #        u[k][i][M2] = top_bc(x, t)

        A_y = -a/h2**2
        B_y = 1/(0.5*tau) + 2*a/h2**2
        C_y = -a/h2**2
        A_x = -a/h1**2
        B_x = 1/(0.5*tau) + 2*a/h1**2
        C_x = -a/h1**2
        for k in range(N):
            u_half = np.zeros((Mx+1, My+1))
            
            for j in range(1, My):   # прогонка с дробным шагом по x
                xi = np.zeros((Mx+1))
                eta = np.zeros((Mx+1))
                xi[1] = -C_x / B_x
                eta[1] = (f(x[0], y[j], t[k]) + u[k][0][j]/tau) / B_x
                
                for i in range(1, Mx):
                    xi[i+1] = -C_x/(A_x*xi[i] + B_x)
                    if(k==0):
                        phi = u[0][i][j+1]/h2**2 + (1/(0.5*tau) - 2/h2**2)*u[0][i][j] + u[0][i][j-1]/h2**2 + f(x[i], y[j], t[0]+tau/2)
                        eta[i+1] = (phi - A_x*eta[i])/(A_x*xi[i] + B_x)
                    if(k>0):
                        phi = u[k][i][j+1]/h2**2 + (1/(0.5*tau) - 2/h2**2)*u[k][i][j] + u[k][i][j-1]/h2**2 + f(x[i], y[j], t[k]+tau/2)
                        eta[i+1] = (phi - A_x*eta[i])/(A_x*xi[i] + B_x)
                
                u_half[Mx][j] = (right*h1 + eta[Mx])/(1 - xi[Mx]) # ГУ справа
                for i in range(Mx-1, -1, -1):
                    u_half[i][j] = xi[i+1]*u_half[i+1][j] + eta[i+1]
            
            
            for j in range(0, int(My/2 - My/5*1/2)):              # граничное условие слева
                u_half[0][j] = u_half[1][j] + left*h1
            for j in range(int(My/2 + My/5*1/2)+1, My+1):              # граничное условие слева
                u_half[0][j] = u_half[1][j] + left*h1
            for j in range(int(My/2 - My/5*1/2), int(My/2 + My/5*1/2)+1):              # граничное условие слева
                u_half[0][j] = 1
            for j in range(My+1):              # граничное условие справа
                u_half[Mx][j] = u_half[Mx-1][j] + right*h1
            
            for i in range(Mx+1):
                u_half[i][0] = u_half[i][1] - h2*bottom
                u_half[i][My] = u_half[i][My-1] + h2*top
                
            
            for i in range(1, Mx):   # прогонка по y
                xi = np.zeros((My+1))
                eta = np.zeros((My+1))
                xi[1] = -C_y / B_y
                eta[1] = (f(x[i], y[0], t[k]) + u[k][i][0]/tau) / B_y
                for j in range(1, My):
                    xi[j+1] = -C_y/(A_y*xi[j] + B_y)
                    if(k==0):
                        phi = u_half[i+1][j]/h1**2 + (1/(0.5*tau) - 2/h1**2)*u_half[i][j] + u_half[i-1][j]/h1**2 + f(x[i], y[j], t[0]+tau/2)
                        eta[j+1] = (phi - A_y*eta[j])/(A_y*xi[j] + B_y)
                    if(k>0):
                        phi = u_half[i+1][j]/h1**2 + (1/(0.5*tau) - 2/h1**2)*u_half[i][j] + u_half[i-1][j]/h1**2 + f(x[i], y[j], t[k]+tau/2)
                        eta[j+1] = (phi - A_y*eta[j])/(A_y*xi[j] + B_y)
                
                u[k+1][i][My] = (top*h2 + eta[My]) / (1 - xi[My]) # ГУ сверху
                for j in range(My-1, -1, -1):
                    u[k+1][i][j] = xi[j+1]*u[k+1][i][j+1] + eta[j+1]
            
            
            for j in range(0, int(My/2 - My/5*1/2)):              # граничное условие слева
                u[k+1][0][j] = u[k+1][1][j] + left*h1
            for j in range(int(My/2 + My/5*1/2)+1, My+1):              # граничное условие слева
                u[k+1][0][j] = u[k+1][1][j] + left*h1
            for j in range(int(My/2 - My/5*1/2), int(My/2 + My/5*1/2)+1):              # граничное условие слева
                u[k+1][0][j] = 1
            for j in range(My+1):              # граничное условие справа
                u[k+1][Mx][j] = u[k+1][Mx-1][j] + right*h1
            
            for i in range(Mx+1):              # граничное условие снизу и сверху
                u[k+1][i][0] = u[k+1][i][1] - bottom*h2
                u[k+1][i][My] = u[k+1][i][My-1] + top*h2
        
        
        
        return u

    def solve_parabolic_equation_2d_LODS(self):
        T = self.T
        Lx = self.Lx
        Ly = self.Ly
        N = self.N
        Mx = self.Mx
        My = self.My
        a = self.a
        f = self.f
        init_cond = self.init_cond
        left_bc = self.left_bc
        right_bc = self.right_bc
        bottom_bc = self.bottom_bc
        top_bc = self.top_bc
        
        tau = T/N
        h1 = Lx/Mx
        h2 = Ly/My
        mu1 = tau/(h1*h1)
        mu2 = tau/(h2*h2)
        
        tau = T/N
        h1 = Lx/Mx
        h2 = Ly/My

        t = np.linspace(0, T, N+1)
        x = np.linspace(0, Lx, Mx+1)
        y = np.linspace(0, Ly, My+1)
        u = np.zeros((N+1, Mx+1, My+1))

        u[0, :, :] = init_cond(x, y)

        u[:, 0, :] = left_bc(y, t)
        u[:, -1, :] = right_bc(y, t)
        u[:, :, 0] = bottom_bc(x, t)
        u[:, :, -1] = top_bc(x, t)
        
        #for i in range(M1+1): # нач условие
        #    for j in range(M2+1):
        #        u[0][i][j] = init_cond(x, y)

        #for j in range(0, int(M2/2 - M2/5*1/2)):              # граничное условие слева
        #    for k in range(N+1):
        #        u[k][0][j] = left_bc(y, t)
        #for j in range(M2+1):              # граничное условие справа
        #    for k in range(N+1):
        #        u[k][M1][j] = right_bc(y, t)
        #for i in range(M1+1):              # граничное условие снизу и сверху
        #    for k in range(N+1):
        #        u[k][i][0] = bottom_bc(x, t)
        #        u[k][i][M2] = top_bc(x, t)

        A_y = -a/h2**2
        B_y = 2*a/h2**2 + a/tau
        C_y = -a/h2**2
        A_x = -a/h1**2
        B_x = 2*a/h1**2 + a/tau
        C_x = -a/h1**2
        for k in range(N):
            u_half = np.zeros((Mx+1, My+1))

            for i in range(1, Mx): # прогонка с дробным шагом по y
                xi = np.zeros((My+1))
                eta = np.zeros((My+1))
                xi[1] = 0
                eta[1] = 0 # ГУ снизу
                for j in range(1, My):
                    xi[j+1] = -C_x/(A_x*xi[j] + B_x)
                    if(k==0):
                        phi = f(x[i], y[j], t[0]) + u[0][i][j]/tau
                        eta[j+1] = (phi - A_x*eta[j])/(A_x*xi[j] + B_x)
                    if(k>0):
                        phi = f(x[i], y[j], t[k]) + u[k][i][j]/tau
                        eta[j+1] = (phi - A_x*eta[j])/(A_x*xi[j] + B_x)

                u_half[i][My] = (eta[My]) / (1 - xi[My]) # ГУ сверху
                for j in range(My-1, -1, -1):
                    u_half[i][j] = xi[j+1]*u_half[i][j+1] + eta[j+1]


            for j in range(1, My):  # прогонка с дробным шагом по x
                xi = np.zeros((Mx+1))
                eta = np.zeros((Mx+1))

                xi[1] = 0
                eta[1] = 0

                for i in range(1, Mx):
                    xi[i+1] = -C_y/(A_y*xi[i] + B_y)
                    if(k==0):
                        phi = f(x[i], y[j], t[0]) + u_half[i][j]/tau
                        eta[i+1] = (phi - A_y*eta[i])/(A_y*xi[i] + B_y)
                    if(k>0):
                        phi = f(x[i], y[j], t[k]) + u_half[i][j]/tau
                        eta[i+1] = (phi - A_y*eta[i])/(A_y*xi[i] + B_y)

                u[k+1][Mx][j] = (eta[Mx])/(1 - xi[Mx]) # ГУ справа
                for i in range(Mx-1, -1, -1):
                    u[k+1][i][j] = xi[i+1]*u[k+1][i+1][j] + eta[i+1]
        
        return u