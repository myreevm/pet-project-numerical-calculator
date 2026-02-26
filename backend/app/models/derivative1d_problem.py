from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

from ..parser.derivative1d_parser import Derivative1DParser

class ProblemMethod(str, Enum):
    LEFT = "left"
    CENTRAL = "central"
    RIGHT = "right"

class Derivative1DProblem(BaseModel):
    x: float = Field()
    h: float = Field(gt=0)
    f_expr: str
    
    f_func: Callable[[float], float] | None = None

    method: ProblemMethod

    @model_validator(mode="after")
    def build_callables(self):
        try:
            self.f_func = Derivative1DParser.parse_f(self.f_expr)
        except ValueError as e:
            raise ValueError(f"f_expr error: {e}")

        return self

