from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

from ..parser.nonlinear_parser import NonlinearEquationParser

#class ProblemMethod(str, Enum):
#    EULER = "euler"
#    SYMMETRIC_EULER = "symmetric_euler"

class NonlinearEquationProblem(BaseModel):
    eps: float = Field(gt=0)
    x0: float
    f_expr: str

    #method: ProblemMethod

    f_func: Callable[[float], float] | None = None


    @model_validator(mode="after")
    def build_callables(self):
        try:
            self.f_func = NonlinearEquationParser.parse_f(
                self.f_expr
            )
        except ValueError as e:
            raise ValueError(f"f function error: {e}")

        return self

