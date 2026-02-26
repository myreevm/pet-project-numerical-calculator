# routers/elliptic_router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import numpy as np
import base64
from io import BytesIO
import matplotlib.pyplot as plt
from enum import Enum

from app.models.derivative1d_problem import ProblemMethod
from app.models.derivative1d_problem import Derivative1DProblem
from app.utils.derivative import Derivative1DSolver

router = APIRouter(prefix="/api/derivative", tags=["derivative"])

@router.post("/solve")
def solve(problem: Derivative1DProblem):
    problemSolver = Derivative1DSolver(problem)
    try:
        if problem.method == ProblemMethod.LEFT:
            result = problemSolver.left_derivative()
        elif problem.method == ProblemMethod.CENTRAL:
            result = problemSolver.central_derivative()
        else:# problem.method == ProblemMethod.right:
            result = problemSolver.right_derivative()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка решения: {e}")


    return {
        "result": result
    }
