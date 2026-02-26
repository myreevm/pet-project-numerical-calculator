import numpy as np

class Parabolic1DParser():
    def parse_f(T, N, L, M, f_expr=None, f_values=None):
        t = np.linspace(0, T, N+1)
        x = np.linspace(0, L, M+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (M+1, N+1):
                raise ValueError("f_values должен иметь форму (M+1, N+1)")
            return lambda xx, tt: arr  # игнорируем вход, возвращаем массив

        if f_expr is not None:
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def f_callable(xarr, tarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "x": xarr, "t": tarr})
                    # если результат — число, преобразуем в массив той же формы
                    if np.isscalar(val):
                        val = np.full_like(xarr, float(val))
                    return val
                except Exception as e:
                    raise ValueError("Неизвестная переменная для функции правой части"+str(e))
            return f_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")

    def parse_init(L:float, M:int, f_expr=None, f_values=None):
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

            def init_callable(xarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "x": xarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(xarr, float(val))
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная для начального условия"+str(e))
            return init_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")

    def parse_boundary(T:float, N:int, f_expr:str=None, f_values:list=None):
        t = np.linspace(0, T, N+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape[0] != t.shape[0]:
                raise ValueError("f_values должен иметь длину M+1")
            return lambda tt: arr  # возвращаем массив (игнорируем xx)

        if f_expr is not None:
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def boundary_callable(tarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "t": tarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(tarr, float(val))
                    
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная для граничного условия "+str(e))
            return boundary_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")