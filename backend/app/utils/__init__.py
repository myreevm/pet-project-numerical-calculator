from .derivative import Derivative1DSolver
from .integral import Integral1DSolver
from .parabolic_equation_1d import Parabolic1DSolver
from .parabolic_equation_2d import Parabolic2DSolver
from .frac_parabolic_equation_1d import ParabolicFracSolver
from .parabolic1d_inverse import Parabolic1DInverseSolver
from .hyperbolic1d_equation import Hyperbolic1DSolver
from .elliptic_equation_1d import Elliptic1DSolver
from .elliptic_equation_2d import Elliptic2DSolver
from .elliptic1d_inverse import Elliptic1DInverseProblem
from .ode_first_order import Ode1Solver
from .ode_second_order import Ode2Solver
from .nonlinear import NonlinearEquationSolver
from .stg import STGSolver
from .wastewater_treatment import solve_wastewater

__all__ = [
    'Derivative1DSolver',
    'Integral1DSolver',
    'ParabolicFracSolver',
    'Parabolic1DSolver',
    'Parabolic2DSolver',
    'Parabolic1DInverseSolver',
    'Hyperbolic1DSolver',
    'Elliptic1DSolver',
    'Elliptic2DSolver',
    'Elliptic1DInverseProblem',
    'Ode1Solver',
    'Ode2Solver',
    'NonlinearEquationSolver',
    'STGSolver',
    'solve_wastewater',
]