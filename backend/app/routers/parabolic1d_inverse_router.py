# routers/elliptic_router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Union, List
import numpy as np
import base64
from io import BytesIO
import matplotlib.pyplot as plt
from enum import Enum
import numexpr as ne
import sympy as sp

#from app.models.ode1_problem import ProblemMethod
from app.models.parabolic1d_inverse_problem import Parabolic1DInverseProblem
from app.utils.parabolic1d_inverse import Parabolic1DInverseSolver

router = APIRouter(prefix="/api/inverse_parabolic1d", tags=["inverse_parabolic1d"])

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    plt.close(fig)
    return "data:image/png;base64," + b64

@router.post("/solve")
def solve(problem: Parabolic1DInverseProblem):
    problemSolver = Parabolic1DInverseSolver(problem)
    try:
        #start_time = time.time()
        x, f_k, f_exact = problemSolver.solve_inverse_parabolic()
        #elapsed_time = time.perf_counter() - start_time
        pass
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка решения: {e}")


    fig1 = plt.figure(figsize=(6, 4))
    plt.plot(x, f_k[len(f_k)//2], label='Восстановленный f')
    plt.plot(x, f_exact[len(f_exact)//2], label='Точный f')
    plt.xlabel('x')
    plt.ylabel('f(x, t)')
    plt.title('t = 0.5')
    plt.legend()
    plt.grid()
    img_line = _plot_to_base64(fig1)


    return {
        "img_line": img_line
    }
