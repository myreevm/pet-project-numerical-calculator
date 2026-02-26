from enum import Enum
from typing import Callable, Optional

from pydantic import BaseModel, Field, model_validator

#class ProblemMethod(str, Enum):
#    WITHDIFFUSION = 'withdiffusion'
#    WITHOUTDIFFUSION = 'withoutdiffusion'

class STGProblem(BaseModel):
    u10: float
    u20: float
    u30: float
    t0: float
    t_end: float
    h: float
    mu1: float
    mu2: float
    gamma1: float
    gamma2: float
    gamma3: float
    #method: ProblemMethod

