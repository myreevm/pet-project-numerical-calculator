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

#from app.models.elliptic1d_problem import ProblemMethod
from app.models.elliptic2d_problem import Elliptic2DProblem
from app.utils.elliptic_equation_2d import Elliptic2DSolver

router = APIRouter(prefix="/api/elliptic2d", tags=["elliptic2d"])

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", dpi=150)
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode("utf-8")
    plt.close()
    return img_base64

@router.post("/solve")
def solve(problem: Elliptic2DProblem):
    problemSolver = Elliptic2DSolver(problem)    
    try:
        x, y, u = problemSolver.solve_elliptic_equation_2d()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"{e}")

    fig, ax = plt.subplots()

    contour1 = ax.contourf(x, y, u.T, levels=20)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title("Решение")
    fig.colorbar(contour1, ax=ax)

    img_line = _plot_to_base64(fig)
    plt.close(fig)
    
    return {
        "x": x.tolist(),
        "u": u.tolist(),
        "img_line": img_line,
    }
