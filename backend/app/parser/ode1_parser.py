import numpy as np

class Ode1Parser():
    def parse_f(L, M, f_expr=None, f_values=None):
        x = np.linspace(0, L, M+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape[0] != x.shape[0]:
                raise ValueError("f_values должен иметь длину M+1")
            return lambda xx: arr  # возвращаем массив (игнорируем xx)

        if f_expr is not None:
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def f_callable(xarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "x": xarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(xarr, float(val))
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная")
            return f_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")