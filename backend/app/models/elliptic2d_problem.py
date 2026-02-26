from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

from ..parser.elliptic2d_parser import Elliptic2DParser

#class ProblemMethod(str, Enum):
#    EULER = "euler"
#    SYMMETRIC_EULER = "symmetric_euler"

class Elliptic2DProblem(BaseModel):
    Lx: float = Field(gt=0)
    Ly: float = Field(gt=0)
    M: int = Field(gt=1)
    a: float = Field()

    left_bc: str
    right_bc: str
    bottom_bc: str
    top_bc: str
    f_expr: str

    #method: ProblemMethod
    left_bc_func: Callable[[float], float] | None = None
    right_bc_func: Callable[[float], float] | None = None
    bottom_bc_func: Callable[[float], float] | None = None
    top_bc_func: Callable[[float], float] | None = None
    f_func: Callable[[float, float], float] | None = None

    @model_validator(mode="after")
    def build_callables(self):
        try:
            self.left_bc_func = Elliptic2DParser.parse_boundary_lr(
                self.Ly, self.M, self.left_bc
            )
        except ValueError as e:
            raise ValueError(f"left_bc error: {e}")

        try:
            self.right_bc_func = Elliptic2DParser.parse_boundary_lr(
                self.Ly, self.M, self.right_bc
            )
        except ValueError as e:
            raise ValueError(f"right_bc error: {e}")
        
        try:
            self.bottom_bc_func = Elliptic2DParser.parse_boundary_bt(
                self.Lx, self.M, self.bottom_bc
            )
        except ValueError as e:
            raise ValueError(f"right_bc error: {e}")
        
        try:
            self.top_bc_func = Elliptic2DParser.parse_boundary_bt(
                self.Lx, self.M, self.top_bc
            )
        except ValueError as e:
            raise ValueError(f"right_bc error: {e}")
        
        try:
            self.f_func = Elliptic2DParser.parse_f(
                self.Lx, self.Ly, self.M, self.f_expr
            )
        except ValueError as e:
            raise ValueError(f"init_cond error: {e}")

        return self

