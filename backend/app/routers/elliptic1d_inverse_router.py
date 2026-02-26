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

from app.models.elliptic1d_inverse_problem import ProblemMethod
from app.models.elliptic1d_inverse_problem import Elliptic1DInverseProblem
from app.utils.elliptic1d_inverse import Elliptic1DInverseSolver

router = APIRouter(prefix="/api/inverse_elliptic1d", tags=["inverse_elliptic1d"])

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    plt.close(fig)
    return "data:image/png;base64," + b64

@router.post("/solve")
def solve(problem: Elliptic1DInverseProblem):
    problemSolver = Elliptic1DInverseSolver(problem)
    try:
        #start_time = time.time()
        if problem.method == ProblemMethod.SIMPLE_ITER:
            fk, f = problemSolver.simple_iter_method()
        else:
            fk, f = problemSolver.tikhonov_method()
        #elapsed_time = time.perf_counter() - start_time
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка решения: {e}")

    # --- 1D plot ---
    fig1 = plt.figure(figsize=(6,4))
    plt.plot(fk, label='прибл.')
    plt.plot(f, label='точная')
    plt.legend()
    plt.grid()
    img_line = _plot_to_base64(fig1)

    return {
        "img_line": img_line,
    }
