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

#from app.models.hyperbolic1d_problem import ProblemMethod
from app.models.hyperbolic1d_problem import Hyperbolic1DProblem
from app.utils.hyperbolic1d_equation import Hyperbolic1DSolver

router = APIRouter(prefix="/api/hyperbolic1d", tags=["hyperbolic1d"])

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    plt.close(fig)
    return "data:image/png;base64," + b64

@router.post("/solve")
def solve(problem: Hyperbolic1DProblem):
    problemSolver = Hyperbolic1DSolver(problem)
    try:
        #start_time = time.time()
        x, u = problemSolver.solve_hyperbolic_equation_explicit()
        #elapsed_time = time.perf_counter() - start_time
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка решения: {e}")

    # --- 1D plot (последний момент времени) ---
    fig1 = plt.figure(figsize=(6, 4))
    plt.plot(x, u[-1, :], marker='o')
    plt.xlabel('x')
    plt.ylabel('u(x, T)')
    plt.title('Решение u(x, T) при t = T')
    plt.grid(True)
    img_line = _plot_to_base64(fig1)

    # --- 2D heatmap: эволюция решения во времени ---
    fig2 = plt.figure(figsize=(6, 4))
    # u имеет размерность (N+1, M+1): время x пространство
    plt.imshow(u, aspect='auto', origin='lower', 
            extent=[x[0], x[-1], 0, 1],  # если время нормировано до [0,1]; можно заменить extent=[x[0], x[-1], 0, T]
            interpolation='nearest')
    plt.colorbar(label='u(x, t)')
    plt.xlabel('x')
    plt.ylabel('t (нормированное)')
    plt.title('Эволюция решения u(x, t)')
    img_heat = _plot_to_base64(fig2)


    return {
        "x": x.tolist(),
        "u": u.tolist(),
        "img_line": img_line,
        "img_heat": img_heat
    }
