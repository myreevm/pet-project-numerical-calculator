from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

#from .problem_method import ProblemMethod
from ..parser.parabolic2d_parser import Parabolic2DParser

class ProblemMethod(str, Enum):
    EXPLICIT = 'explicit'
    ADI = 'ADI'
    LODS = 'LODS'

class Parabolic2DProblem(BaseModel):
    T: float = Field(gt=0)
    Lx: float = Field(gt=0)
    Ly: float = Field(gt=0)
    N: int = Field(gt=1)
    Mx: int = Field(gt=1)
    My: int = Field(gt=1)
    a: float = Field(gt=0, description="Коэффициент диффузии")

    init_cond: str
    left_bc: str
    right_bc: str
    bottom_bc: str
    top_bc: str
    f_expr: str

    method: ProblemMethod

    # callable версии (не из JSON)
    init_cond_func: Callable[[float], float] | None = None
    left_bc_func: Callable[[float], float] | None = None
    right_bc_func: Callable[[float], float] | None = None
    bottom_bc_func: Callable[[float, float], float] | None = None
    top_bc_func: Callable[[float, float], float] | None = None
    f_func: Callable[[float, float], float] | None = None


    @model_validator(mode="after")
    def build_callables(self):
        try:
            self.init_cond_func = Parabolic2DParser.parse_init(
                self.Lx, self.Ly, self.Mx, self.My, self.init_cond
            )
        except ValueError as e:
            raise ValueError(f"init_cond error: {e}")

        try:
            self.left_bc_func = Parabolic2DParser.parse_boundary_lr(
                self.T, self.N, self.Ly, self.My, self.left_bc
            )
        except ValueError as e:
            raise ValueError(f"left_bc error: {e}")

        try:
            self.right_bc_func = Parabolic2DParser.parse_boundary_lr(
                self.T, self.N, self.Ly, self.My, self.right_bc
            )
        except ValueError as e:
            raise ValueError(f"right_bc error: {e}")
        
        try:
            self.bottom_bc_func = Parabolic2DParser.parse_boundary_bt(
                self.T, self.N, self.Lx, self.Mx, self.bottom_bc
            )
        except ValueError as e:
            raise ValueError(f"right_bc error: {e}")
        
        try:
            self.top_bc_func = Parabolic2DParser.parse_boundary_bt(
                self.T, self.N, self.Lx, self.Mx, self.top_bc
            )
        except ValueError as e:
            raise ValueError(f"right_bc error: {e}")

        try:
            self.f_func = Parabolic2DParser.parse_f_3d(self.T, self.N, self.Lx, self.Ly, self.Mx, self.My, self.f_expr)
        except ValueError as e:
            raise ValueError(f"f_expr error: {e}")

        return self

