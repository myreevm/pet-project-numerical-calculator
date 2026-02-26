import numpy as np
import pytest

from app.models.parabolic1d_problem import Parabolic1DProblem
from app.utils.frac_parabolic_equation_1d import ParabolicFracSolver


@pytest.fixture
def parabolic_problem():
    data = {
        "T": 10,
        "L": 1,
        "N": 50,
        "M": 100,
        "a": 1,
        "alpha": 0.5,
        "init_cond": "sin(2*pi*x)",
        "left_bc": "t**2",
        "right_bc": "t+1",
        "f_expr": "sin(pi*x)",
        "method": "crank_nicolson"
    }

    return Parabolic1DProblem(**data).build_functions()


def test_crank_nicolson_solver_runs(parabolic_problem):
    solver = ParabolicFracSolver(parabolic_problem)

    x, t, u = solver.solve_crank_nicolson()

    # базовые sanity-check'и
    assert x is not None
    assert t is not None
    assert u is not None


def test_crank_nicolson_shapes(parabolic_problem):
    solver = ParabolicFracSolver(parabolic_problem)

    x, t, u = solver.solve_crank_nicolson()

    # x и t — одномерные сетки
    assert x.ndim == 1
    assert t.ndim == 1

    # u — 2D
    assert u.ndim == 2

    # допустимые варианты ориентации
    assert u.shape in {
        (len(t), len(x)),
        (len(x), len(t)),
    }


def test_solution_is_finite(parabolic_problem):
    solver = ParabolicFracSolver(parabolic_problem)

    _, _, u = solver.solve_crank_nicolson()

    assert np.all(np.isfinite(u))
