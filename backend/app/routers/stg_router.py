# routers/elliptic_router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import numpy as np
import base64
from io import BytesIO
from enum import Enum
import matplotlib.pyplot as plt

from app.models.stg_problem import ProblemMethod
from app.models.stg_problem import STGProblem
from app.utils.stg import STGSolver

router = APIRouter(prefix="/api/stg", tags=["stg"])

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    plt.close(fig)
    return "data:image/png;base64," + b64

@router.post("/solve")
def solve(problem: STGProblem):
    problemSolver = STGSolver(problem)
    try:
        if problem.method == ProblemMethod.WITHDIFFUSION:
            t, u1, u2, u3 = problemSolver.solve_solid_tumor_with_diffusion()
        else:
            t, u1, u2, u3 = problemSolver.solve_solid_tumor_without_diffusion()
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"{e}")

    fig1 = plt.figure(figsize=(6,4))
    plt.plot(t, u1, label='Хищник', color='red')
    plt.plot(t, u2, label='Жертва', color='green')
    plt.plot(t, u3, label='Мертвые клетки', color='blue')
    plt.xlabel('Время t')
    plt.ylabel('Плотность клеток')
    plt.legend()
    plt.grid()
    # --- 1D plot ---
    #fig1 = plt.figure(figsize=(6,4))
    #plt.plot(x, u, marker='o')
    #plt.xlabel('x')
    #plt.ylabel('u(x)')
    #plt.grid()
    #plt.title('Решение u(x)')
    img_line = _plot_to_base64(fig1)

    return {
        "img_line": img_line
    }
