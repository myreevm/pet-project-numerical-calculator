from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

from ..parser.ode1_parser import Ode1Parser

class ProblemMethod(str, Enum):
    SIMPLE_ITER = "simple_iter"
    TIKHONOV = "tikhonov"

class Elliptic1DInverseProblem(BaseModel):
    L: float = Field(gt=0)
    M: int = Field(gt=1)
    a: float = Field()
    alpha: float = Field(gt=0)
    delta: float = Field(gt=0)
    max_iter: int = Field(gt=1)
    left_bc: float
    right_bc: float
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

