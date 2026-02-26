from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

from ..parser.ode1_parser import Ode1Parser

class ProblemMethod(str, Enum):
    LEFT = "left"
    MIDDLE = "middle"
    RIGHT = "right"
    TRAPEZOID = "trapezoid"
    SIMPSON = "simpson"

class Integral1DProblem(BaseModel):
    a: float = Field(gt=0)
    b: float = Field(gt=0)
    n: int = Field(gt=0)
    f_expr: str
    
    f_func: Callable[[float, float], float] | None = None

    method: ProblemMethod

    @model_validator(mode="after")
    def build_callables(self):
        try:
            self.f_func = Ode1Parser.parse_f(self.b - self.a, self.n, self.f_expr)
        except ValueError as e:
            raise ValueError(f"f_expr error: {e}")

        return self

