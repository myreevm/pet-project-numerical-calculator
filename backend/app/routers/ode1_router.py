# routers/elliptic_router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import numpy as np
import base64
from io import BytesIO
from enum import Enum
import matplotlib.pyplot as plt

from app.models.ode1_problem import ProblemMethod
from app.models.ode1_problem import Ode1Problem
from app.utils.ode_first_order import Ode1Solver

router = APIRouter(prefix="/api/ode1", tags=["ode1"])

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    plt.close(fig)
    return "data:image/png;base64," + b64

@router.post("/solve")
def solve(problem: Ode1Problem):
    problemSolver = Ode1Solver(problem)
    try:
        if (problem.method == ProblemMethod.EULER):
            x, u = problemSolver.euler()
        else:
            x, u = problemSolver.symmetric_euler()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"{e}")

    # --- 1D plot ---
    fig1 = plt.figure(figsize=(6,4))
    plt.plot(x, u, marker='o')
    plt.xlabel('x')
    plt.ylabel('u(x)')
    plt.grid()
    plt.title('Решение u(x)')
    img_line = _plot_to_base64(fig1)

    return {
        "x": x.tolist(),
        "u": u.tolist(),
        "img_line": img_line,
    }
