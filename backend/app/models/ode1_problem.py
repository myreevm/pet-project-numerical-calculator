from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

from ..parser.ode1_parser import Ode1Parser

class ProblemMethod(str, Enum):
    EULER = "euler"
    SYMMETRIC_EULER = "symmetric_euler"

class Ode1Problem(BaseModel):
    L: float = Field(gt=0)
    M: int = Field(gt=1)
    a: float = Field(gt=0, description="Коэффициент диффузии")

    init_cond: float
    f_expr: str

    method: ProblemMethod

    f_func: Callable[[float], float] | None = None


    @model_validator(mode="after")
    def build_callables(self):
        try:
            self.f_func = Ode1Parser.parse_f(
                self.L, self.M, self.f_expr
            )
        except ValueError as e:
            raise ValueError(f"init_cond error: {e}")

        return self

