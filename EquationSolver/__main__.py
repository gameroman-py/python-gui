from typing import Literal, TypedDict, TypeGuard

from tkinter import Tk, Button, Entry, Frame, Label, StringVar

from math import log


class PackKwargs(TypedDict):
    fill: Literal["both"]
    expand: bool
    padx: tuple[Literal[0], Literal[0]]
    pady: tuple[Literal[0], Literal[0]]


class EquationSolver:
    type VALID_SIGN = Literal["", "+", "-", "*", "/", "^"]
    type VALID_NUMBER = str | Literal["", "X", "x", "-", "."]

    type UNNAMED_TYPE_VAR = str | float | Literal["x"]

    _pack_kwargs: PackKwargs = {"fill": "both", "expand": True, "padx": (0, 0), "pady": (0, 0)}
    _pack_kwargs_no_expand: PackKwargs = {
        "fill": "both",
        "expand": False,
        "padx": (0, 0),
        "pady": (0, 0),
    }

    def __init__(self, /):
        self._font = ("Courier", 15)

    def _solve(self, /):
        left = self.left.get().lower()
        if not left:
            left = "0"
            self.left.set("0")
        right = self.right.get().lower()

        if not right:
            right = "0"
            self.right.set("0")

        result = self.result.get().lower()
        if not result:
            result = "x"
            self.result.set("X")

        if (left, right, result).count("x") != 1:
            self.x_var.set("ERROR : More than one X")
            return

        sign = self.sign.get()

        assert self._valid_sign(sign)

        try:
            match sign:
                case "+":
                    self._add(left, right, result)
                case "-":
                    self._sub(left, right, result)
                case "*":
                    self._mul(left, right, result)
                case "/":
                    self._div(left, right, result)
                case "^":
                    self._pow(left, right, result)
                case "":
                    self.x_var.set("ERROR : Missing Sign")
        except SyntaxError:
            self.x_var.set("ERROR : SyntaxError")
        except Exception as e:
            self.x_var.set(f"ERROR : {type(e).__name__} : {e}")

    def _UNNAMED_FUNCTION(self, UNNAMED_PARAMETER: str, /):
        x = round(eval(UNNAMED_PARAMETER), 10)
        x = int(x) if (x == int(x)) else float(x)
        x = float(x) if x > 10**100 else x
        self.x_var.set(f"X = {x}")

    def _add(self, /, left: UNNAMED_TYPE_VAR, right: UNNAMED_TYPE_VAR, result: UNNAMED_TYPE_VAR):
        if left == "x":
            self._UNNAMED_FUNCTION(f"{result}-{right}")
        elif right == "x":
            self._UNNAMED_FUNCTION(f"{result}-{left}")
        else:
            self._UNNAMED_FUNCTION(f"{left}+{right}")

    def _sub(self, /, left: UNNAMED_TYPE_VAR, right: UNNAMED_TYPE_VAR, result: UNNAMED_TYPE_VAR):
        if left == "x":
            self._UNNAMED_FUNCTION(f"{right}+{result}")
        elif right == "x":
            self._UNNAMED_FUNCTION(f"{left}-{result}")
        else:
            self._UNNAMED_FUNCTION(f"{left}-{right}")

    def _mul(self, /, left: UNNAMED_TYPE_VAR, right: UNNAMED_TYPE_VAR, result: UNNAMED_TYPE_VAR):
        if left == "x":
            self._UNNAMED_FUNCTION(f"{result}/{right}")
        elif right == "x":
            self._UNNAMED_FUNCTION(f"{result}/{left}")
        else:
            self._UNNAMED_FUNCTION(f"{left}*{right}")

    def _div(self, /, left: UNNAMED_TYPE_VAR, right: UNNAMED_TYPE_VAR, result: UNNAMED_TYPE_VAR):
        if left == "x":
            self._UNNAMED_FUNCTION(f"{right}*{result}")
        elif right == "x":
            self._UNNAMED_FUNCTION(f"{left}/{result}")
        else:
            self._UNNAMED_FUNCTION(f"{left}/{right}")

    def _pow(self, /, left: UNNAMED_TYPE_VAR, right: UNNAMED_TYPE_VAR, result: UNNAMED_TYPE_VAR):
        if left == "x":
            self._UNNAMED_FUNCTION(f"{result} ** (1/{right})")
        elif right == "x":
            self._UNNAMED_FUNCTION(f"{log.__name__}({result}, {left})")
        else:
            self._UNNAMED_FUNCTION(f"{left}**{right}")

    def _valid_sign(self, string: str, /) -> TypeGuard[VALID_SIGN]:
        return string in ("", "+", "-", "*", "/", "^")

    def _vaild_number(self, string: str, /) -> TypeGuard[VALID_NUMBER]:
        if string in ("", "X", "x", "-", "."):
            return True

        string = string.removesuffix("_")

        try:
            float(string)
        except ValueError:
            return False
        else:
            return True

    def run(self, /):
        self.window = Tk()
        self.window.title("Solver")
        self.window.geometry("275x100")
        self.window.minsize(width=275, height=100)

        vcmd_sign = (self.window.register(self._valid_sign), "%P")
        vcmd_number = (self.window.register(self._vaild_number), "%P")

        main_frame = Frame(self.window)

        equation_frame = Frame(main_frame)

        self.left = StringVar()
        Entry(
            equation_frame,
            width=6,
            font=self._font,
            validate="all",
            validatecommand=vcmd_number,
            textvariable=self.left,
        ).pack(**self._pack_kwargs, side="left")

        self.sign = StringVar()
        Entry(
            equation_frame,
            width=1,
            font=self._font,
            validate="all",
            validatecommand=vcmd_sign,
            textvariable=self.sign,
        ).pack(**self._pack_kwargs_no_expand, side="left")

        self.right = StringVar()
        Entry(
            equation_frame,
            width=6,
            font=self._font,
            validate="all",
            validatecommand=vcmd_number,
            textvariable=self.right,
        ).pack(**self._pack_kwargs, side="left")

        Label(equation_frame, width=1, font=self._font, text="=").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        self.result = StringVar()
        Entry(
            equation_frame,
            width=6,
            font=self._font,
            validate="all",
            validatecommand=vcmd_number,
            textvariable=self.result,
        ).pack(**self._pack_kwargs, side="left")

        equation_frame.pack(**self._pack_kwargs)

        Button(main_frame, text="SOLVE", font=self._font, command=self._solve).pack(
            **self._pack_kwargs
        )

        self.x_var = StringVar(value="X =")
        Label(main_frame, font=self._font, textvariable=self.x_var).pack(**self._pack_kwargs)

        main_frame.pack(**self._pack_kwargs)

        self.window.mainloop()


def main():
    solver = EquationSolver()
    solver.run()


if __name__ == "__main__":
    main()
