import numpy as np

class Elliptic2DParser:
    def parse_f(Lx, Ly, M, f_expr=None, f_values=None):
        x = np.linspace(0, Lx, M+1)
        y = np.linspace(0, Ly, M+1)

        # ---- Если задан массив значений ----
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (M+1, M+1):
                raise ValueError(
                    "f_values должен иметь форму (N+1, N+1)"
                )
            return lambda xx, yy: arr

        # ---- Если задано выражение ----
        if f_expr is not None:
            if isinstance(f_expr, (int, float)):
                return lambda xarr, yarr: np.full_like(xarr, float(f_expr))
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def f_callable(xarr, yarr):
                try:
                    val = eval(
                        f_expr,
                        {"__builtins__": {}},
                        {
                            **allowed,
                            "x": xarr,
                            "y": yarr
                        }
                    )
                    # если результат — число, делаем массив
                    if np.isscalar(val):
                        val = np.full_like(xarr, float(val))
                    return val
                except Exception as e:
                    raise ValueError(
                        "Ошибка в выражении правой части: " + str(e)
                    )

            return f_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")

    def parse_boundary_lr(Ly, M, f_expr=None, f_values=None):
        y = np.linspace(0, Ly, M+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (M+1):
                raise ValueError("f_values должен иметь длину (N+1)")
            return lambda yy: arr  # возвращаем массив (игнорируем xx)

        if f_expr is not None:
            if isinstance(f_expr, (int, float)):
                return lambda yarr: np.full_like(yarr, float(f_expr))
            
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }
            
            def boundary_callable(yarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "y":yarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(yarr, float(val))
                    
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная для граничного условия "+str(e))
            return boundary_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")

    def parse_boundary_bt(Lx, M, f_expr=None, f_values=None):
        x = np.linspace(0, Lx, M+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (M+1):
                raise ValueError("f_values должен иметь длину (N+1)")
            return lambda xx: arr  # возвращаем массив (игнорируем xx)

        if f_expr is not None:
            if isinstance(f_expr, (int, float)):
                return lambda yarr: np.full_like(yarr, float(f_expr))
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def boundary_callable(xarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "x":xarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(xarr, float(val))
                    
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная для граничного условия "+str(e))
            return boundary_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")