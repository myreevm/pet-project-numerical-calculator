from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

from ..parser.parabolic1d_parser import Parabolic1DParser

#class ProblemMethod(str, Enum):
#    EXPLICIT = "explicit"
#    IMPLICIT = "implicit"
#    #CRANK_NICOLSON = "crank_nicolson"

class Hyperbolic1DProblem(BaseModel):
    T: float = Field(gt=0)
    L: float = Field(gt=0)
    N: int = Field(gt=1)
    M: int = Field(gt=1)

    a: float = Field(gt=0, description="Коэффициент диффузии")

    init_cond: str
    init_velocity: str
    left_bc: str
    right_bc: str
    f_expr: str

    #method: ProblemMethod

    # callable версии (не из JSON)
    init_cond_func: Callable[[float], float] | None = None
    init_velocity_func: Callable[[float], float] | None = None
    left_bc_func: Callable[[float], float] | None = None
    right_bc_func: Callable[[float], float] | None = None
    f_func: Callable[[float, float], float] | None = None


    @model_validator(mode="after")
    def build_callables(self):
        try:
            self.init_cond_func = Parabolic1DParser.parse_init(
                self.L, self.M, self.init_cond
            )
        except ValueError as e:
            raise ValueError(f"init_cond error: {e}")

        try:
            self.init_velocity_func = Parabolic1DParser.parse_init(
                self.L, self.M, self.init_velocity
            )
        except ValueError as e:
            raise ValueError(f"init_cond error: {e}")

        try:
            self.left_bc_func = Parabolic1DParser.parse_boundary(
                self.T, self.N, self.left_bc
            )
        except ValueError as e:
            raise ValueError(f"left_bc error: {e}")

        try:
            self.right_bc_func = Parabolic1DParser.parse_boundary(
                self.T, self.N, self.right_bc
            )
        except ValueError as e:
            raise ValueError(f"right_bc error: {e}")

        try:
            self.f_func = Parabolic1DParser.parse_f(self.T, self.N, self.L, self.M, self.f_expr)
        except ValueError as e:
            raise ValueError(f"f_expr error: {e}")

        return self

