import numpy as np

class NonlinearEquationParser():
    def parse_f(f_expr=None, f_values=None):
        if f_expr is not None:
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }
            def f_callable(x):
                try:
                    # Поддержка как скаляров, так и массивов
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "x": x})
                    return val
                except Exception as e:
                    raise ValueError(f"Ошибка в выражении: {e}")
            return f_callable
        
        if f_values is not None:
            # Если передан массив значений, интерполируем
            arr = np.asarray(f_values, dtype=float)
            return lambda x: np.interp(x, np.linspace(0, 1, len(arr)), arr)
        
        raise ValueError("Нужно передать либо f_expr, либо f_values")