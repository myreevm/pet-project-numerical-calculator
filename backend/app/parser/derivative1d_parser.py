import numpy as np

class Derivative1DParser():
    def parse_f(f_expr=None):
        if f_expr is not None:
            # Разрешённые имена в eval
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi
            }
            def f_callable(xarr):
                # Безопасно вычисляем выражение: доступна переменная x (numpy array)
                try:
                    return eval(f_expr, {"__builtins__": {}}, {**allowed, "x": xarr})
                except Exception as e:
                    raise ValueError(f"Ошибка при вычислении f_expr: {e}")
            return f_callable
        raise ValueError("Нужно передать либо f_expr, либо f_values")