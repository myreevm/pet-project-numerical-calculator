# routers/elliptic_router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import numpy as np
import base64
from io import BytesIO
from enum import Enum
import matplotlib.pyplot as plt

#from app.models.ode1_problem import ProblemMethod
from app.models.nonlinear_equation_problem import NonlinearEquationProblem
from app.utils.nonlinear import NonlinearEquationSolver

router = APIRouter(prefix="/api/nonlinear", tags=["nonlinear"])

#class MethodType(str, Enum):
#    euler = 'euler_method'
#    symmetric_euler = 'symmetric_euler_method'

def _to_python_type(val):
    if isinstance(val, np.ndarray):
        # Если массив из одного элемента, вернуть скаляр
        if val.size == 1:
            return float(val.item())
        return val.tolist()
    elif isinstance(val, (np.integer, np.floating)):
        return float(val)
    else:
        return val

def _plot_to_base64(fig):
    buf = BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    plt.close(fig)
    return "data:image/png;base64," + b64

@router.post("/solve")
def solve(problem: NonlinearEquationProblem):
    problemSolver = NonlinearEquationSolver(problem)
    try:
        result, iter, end_time = problemSolver.solve_nonlinear_equation()
        #print(f"Raw result: {result}, type: {type(result)}")
        
        converted = _to_python_type(result)
        #print(f"Converted: {converted}, type: {type(converted)}")
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка решения: {e}")
    
    return {
        "result": converted,
        "iter": iter,
        "end_time": end_time,
    }
