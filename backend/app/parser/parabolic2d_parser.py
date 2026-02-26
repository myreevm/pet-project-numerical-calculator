import numpy as np

class Parabolic2DParser():
    def parse_f_3d(T, N, Lx, Ly, Mx, My, f_expr=None, f_values=None):
        t = np.linspace(0, T, N+1)
        x = np.linspace(0, Lx, Mx+1)
        y = np.linspace(0, Ly, My+1)

        # ---- Если задан массив значений ----
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (Mx+1, My+1, N+1):
                raise ValueError(
                    "f_values должен иметь форму (Mx+1, My+1, N+1)"
                )
            return lambda xx, yy, tt: arr  # игнорируем вход

        # ---- Если задано выражение ----
        if f_expr is not None:
            if isinstance(f_expr, (int, float)):
                return lambda xarr, yarr, tarr: np.full_like(xarr, float(f_expr))
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def f_callable(xarr, yarr, tarr):
                try:
                    val = eval(
                        f_expr,
                        {"__builtins__": {}},
                        {
                            **allowed,
                            "x": xarr,
                            "y": yarr,
                            "t": tarr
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


    def parse_init(Lx, Ly, Mx, My, f_expr=None, f_values=None):
        x = np.linspace(0, Lx, Mx+1)
        y = np.linspace(0, Ly, My+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (Mx+1, My+1):
                raise ValueError("f_values должен иметь длину (Mx+1, My+1)")
            return lambda xx, yy: arr  # возвращаем массив (игнорируем xx)

        if f_expr is not None:
            if isinstance(f_expr, (int, float)):
                return lambda xarr, yarr: np.full_like(xarr, float(f_expr))
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def init_callable(xarr, yarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "x": xarr, "y": yarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(xarr, float(val))
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная для начального условия"+str(e))
            return init_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")

    def parse_boundary_lr(T, N, Ly, My, f_expr=None, f_values=None):
        t = np.linspace(0, T, N+1)
        y = np.linspace(0, Ly, My+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (N+1, My+1):
                raise ValueError("f_values должен иметь длину (M+1, Ny+1)")
            return lambda yy, tt: arr  # возвращаем массив (игнорируем xx)

        if f_expr is not None:
            if isinstance(f_expr, (int, float)):
                return lambda yarr, tarr: np.full_like(yarr, float(f_expr))
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def boundary_callable(yarr, tarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "y":yarr, "t": tarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(yarr, float(val))
                    
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная для левого/правого ГУ "+str(e))
            return boundary_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")

    def parse_boundary_bt(T, N, Lx, Mx, f_expr=None, f_values=None):
        t = np.linspace(0, T, N+1)
        x = np.linspace(0, Lx, Mx+1)
        if f_values is not None:
            arr = np.asarray(f_values, dtype=float)
            if arr.shape != (N+1, Mx+1):
                raise ValueError("f_values должен иметь длину (M+1, Nx+1)")
            return lambda xx, tt: arr  # возвращаем массив (игнорируем xx)

        if f_expr is not None:
            if isinstance(f_expr, (int, float)):
                return lambda xarr, tarr: np.full_like(xarr, float(f_expr))
            allowed = {
                "np": np,
                "sin": np.sin, "cos": np.cos, "tan": np.tan,
                "exp": np.exp, "sqrt": np.sqrt, "log": np.log,
                "pi": np.pi, "e": np.e
            }

            def boundary_callable(xarr, tarr):
                try:
                    val = eval(f_expr, {"__builtins__": {}}, {**allowed, "x":xarr, "t": tarr})
                    # если результат — число, преобразуем в массив той же длины, что xarr
                    if np.isscalar(val):
                        val = np.full_like(xarr, float(val))
                    
                    return val
                except Exception as e:
                    #raise ValueError(f"Нет переменной x в функции правой части")
                    raise ValueError(f"Неизвестная переменная для нижнего/верхнего ГУ "+str(e))
            return boundary_callable

        raise ValueError("Нужно передать либо f_expr, либо f_values")