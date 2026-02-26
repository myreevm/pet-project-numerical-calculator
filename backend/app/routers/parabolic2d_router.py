# routers/elliptic_router.py
import asyncio
from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool
from pydantic import BaseModel
from typing import Optional, Union, List
import numpy as np
import base64
from io import BytesIO
import matplotlib.pyplot as plt
from enum import Enum
import numexpr as ne
import sympy as sp

from app.models.parabolic2d_problem import ProblemMethod
from app.models.parabolic2d_problem import Parabolic2DProblem
from app.utils.base_solver import SolverFactory
from app.utils.parabolic_equation_2d import Parabolic2DSolver

router = APIRouter(prefix="/api/parabolic2d", tags=["parabolic2d"])

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    plt.close(fig)
    return "data:image/png;base64," + b64

@router.post("/solve")
async def solve(problem: Parabolic2DProblem):
    Solver = SolverFactory.create(problem)
    try:
        #start_time = time.time()
        if problem.method == ProblemMethod.EXPLICIT:
            u = await run_in_threadpool(Solver.solve_parabolic_equation_2d_explicit)
        elif(problem.method == ProblemMethod.ADI):
            u = Solver.solve_parabolic_equation_2d_ADI()
        else:
            u = Solver.solve_parabolic_equation_2d_LODS()
        #elapsed_time = time.perf_counter() - start_time
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка решения: {e}")

    # --- 1D plot (последний момент времени) ---
    fig1 = plt.figure(figsize=(6, 4))
    plt.imshow(u[0].T, origin="lower")
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Решение u при t = 0')
    plt.colorbar()
    img_line1 = _plot_to_base64(fig1)

    fig2 = plt.figure(figsize=(6, 4))
    plt.imshow(u[len(u)//2].T, origin="lower")
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Решение u при t = T/2')
    plt.colorbar()
    img_line2 = _plot_to_base64(fig2)

    fig3 = plt.figure(figsize=(6, 4))
    plt.imshow(u[len(u)-1].T, origin="lower")
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Решение u при t = T')
    plt.colorbar()
    img_line3 = _plot_to_base64(fig3)

    return {
        "u": u.tolist(),
        "img_line1": img_line1,
        "img_line2": img_line2,
        "img_line3": img_line3
    }
