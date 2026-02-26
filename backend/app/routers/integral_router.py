# routers/elliptic_router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import numpy as np
import base64
from io import BytesIO
import matplotlib.pyplot as plt
from enum import Enum

from app.models.integral1d_problem import ProblemMethod
from app.models.integral1d_problem import Integral1DProblem
from app.utils.integral import Integral1DSolver

router = APIRouter(prefix="/api/integral", tags=["integral"])

@router.post("/solve")
def solve(problem: Integral1DProblem):
    problemSolver = Integral1DSolver(problem)
    try:
        if problem.method == ProblemMethod.LEFT:
            result, end_time = problemSolver.left_rectangle_method()
        elif problem.method == ProblemMethod.MIDDLE:
            result, end_time = problemSolver.middle_rectangle_method()
        elif problem.method == ProblemMethod.RIGHT:
            result, end_time = problemSolver.right_rectangle_method()
        elif problem.method == ProblemMethod.TRAPEZOID:
            result, end_time = problemSolver.trapezoid_method()
        elif problem.method == ProblemMethod.SIMPSON:
            result, end_time = problemSolver.simpson_method()
        else:
            raise HTTPException(status_code=400, detail="Неизвестный метод вычисления интеграла.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка решения: {e}")


    return {
        "result": result,
        "end_time": end_time,
    }
