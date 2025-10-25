from typing import Literal, TypedDict

from tkinter import Tk, Button, Entry, Frame, Label, StringVar

import random


class PackKwargs(TypedDict):
    fill: Literal["both"]
    expand: bool
    padx: tuple[Literal[0], Literal[0]]
    pady: tuple[Literal[0], Literal[0]]


class Guesser:
    _pack_kwargs: PackKwargs = {"fill": "both", "expand": True, "padx": (0, 0), "pady": (0, 0)}
    _pack_kwargs_no_expand: PackKwargs = {
        "fill": "both",
        "expand": False,
        "padx": (0, 0),
        "pady": (0, 0),
    }

    def __init__(self, /):
        self._font = ("Courier", 15)

        self.SIGNS = ("+", "-", "*", "/")
        self.MAX_RESULT = 200
        self.MAX_NUMBER = 40

    def _is_valid_res(self, string: str, /):
        if string == "":
            return True

        if " " in string:
            return False

        try:
            return 0 < int(string) <= self.MAX_RESULT * 2
        except ValueError:
            return False

    def _guess_res(self, /):
        self.window.title("Guess the result")
        self.window.geometry("380x50")

        self.player_input = StringVar()

        vcmd = (self.window.register(self._is_valid_res), "%P")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        self.prompt = f"{self._expression} = "

        Label(self.main_frame, text=self.prompt, font=self._font, width=15, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        Entry(
            self.main_frame,
            validate="all",
            validatecommand=vcmd,
            font=self._font,
            textvariable=self.player_input,
            width=4,
        ).pack(**self._pack_kwargs_no_expand, side="left")
        Button(self.main_frame, text="Enter", bd=3, command=self._check_res, font=self._font).pack(
            **self._pack_kwargs
        )

        self.main_frame.pack(**self._pack_kwargs)

    def _check_res(self, /):
        player_input = self.player_input.get()

        if player_input == "":
            return

        if str(self.result) == player_input:
            output = f"Correct! {self._expression} = {self.result}"
        else:
            output = f"Incorrect! {self._expression} = {self.result}"

        self.window.title(self.prompt)
        self.window.geometry("320x120")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        Label(self.main_frame, text=output, font=self._font).pack(**self._pack_kwargs)
        Button(self.main_frame, text="Again", bd=3, command=self._options, font=self._font).pack(
            **self._pack_kwargs
        )

        self.main_frame.pack(**self._pack_kwargs)

    def _is_valid_x(self, string: str, /):
        if string == "":
            return True

        if " " in string:
            return False

        try:
            return 0 < int(string) <= self.MAX_NUMBER * 3
        except ValueError:
            return False

    def _guess_x(self, /):
        self._x_pos = random.randint(0, 2)

        self.prompt = (
            f"X {self.sign1} {self.num2} {self.sign2} {self.num3} = {self.result}",
            f"{self.num1} {self.sign1} X {self.sign2} {self.num3} = {self.result}",
            f"{self.num1} {self.sign1} {self.num2} {self.sign2} X = {self.result}",
        )[self._x_pos]

        self.window.title("Guess X")
        self.window.geometry("300x50")

        self.player_input = StringVar()

        vcmd = (self.window.register(self._is_valid_x), "%P")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        entry = Entry(
            self.main_frame,
            validate="all",
            validatecommand=vcmd,
            font=self._font,
            textvariable=self.player_input,
            width=3,
        )

        if self._x_pos == 0:
            entry.pack(**self._pack_kwargs_no_expand, side="left")
        else:
            Label(self.main_frame, text=self.num1, font=self._font, width=2, anchor="w").pack(
                **self._pack_kwargs_no_expand, side="left"
            )

        Label(self.main_frame, text=self.sign1, font=self._font, width=1, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        if self._x_pos == 1:
            entry.pack(**self._pack_kwargs_no_expand, side="left")
        else:
            Label(self.main_frame, text=self.num2, font=self._font, width=2, anchor="w").pack(
                **self._pack_kwargs_no_expand, side="left"
            )

        Label(self.main_frame, text=self.sign2, font=self._font, width=1, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        if self._x_pos == 2:
            entry.pack(**self._pack_kwargs_no_expand, side="left")
        else:
            Label(self.main_frame, text=self.num3, font=self._font, width=2, anchor="w").pack(
                **self._pack_kwargs_no_expand, side="left"
            )

        Label(self.main_frame, text=f"= {self.result}", font=self._font, width=5, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        Button(self.main_frame, text="Enter", bd=3, command=self._check_x, font=self._font).pack(
            **self._pack_kwargs
        )

        self.main_frame.pack(**self._pack_kwargs)

    def _check_x(self, /):
        player_input = self.player_input.get()

        if player_input == "":
            return

        answer = str((self.num1, self.num2, self.num3)[self._x_pos])

        if answer == player_input:
            output = f"Correct! X = {answer}"
        else:
            output = f"Incorrect! X = {answer}"

        self.window.title(self.prompt)
        self.window.geometry("320x150")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        Label(self.main_frame, text=output, font=self._font).pack(**self._pack_kwargs)
        Label(self.main_frame, text=f"{self._expression} = {self.result}", font=self._font).pack(
            **self._pack_kwargs
        )
        Button(self.main_frame, text="Again", bd=3, command=self._options, font=self._font).pack(
            **self._pack_kwargs
        )

        self.main_frame.pack(**self._pack_kwargs)

    def _is_valid_sign(self, string: str, /):
        if string == "":
            return True

        return string in self.SIGNS

    def _guess_sign(self, /):

        self.window.title("Guess X")
        self.window.geometry("300x50")

        self.player_input = StringVar()

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        Label(self.main_frame, text=self.num1, font=self._font, width=2, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        Label(self.main_frame, text=self.sign1, font=self._font, width=1, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        Label(self.main_frame, text=self.num2, font=self._font, width=2, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        Label(self.main_frame, text=self.sign2, font=self._font, width=1, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        Label(self.main_frame, text=self.num3, font=self._font, width=2, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )

        Label(self.main_frame, text=f"= {self.result}", font=self._font, width=5, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        Button(self.main_frame, text="Enter", bd=3, command=self._check_x, font=self._font).pack(
            **self._pack_kwargs
        )

    def _check_sign(self, /):
        player_input = self.player_input.get()

        if player_input == "":
            return

        print(f"{self.num1} [?] {self.num2} [?] {self.num3} = {self.result}")
        if (
            eval(
                str(self.num1)
                + input("\nEnter 1st sign ")
                + str(self.num2)
                + input("Enter 2nd sign ")
                + str(self.num3)
            )
            == self.result
        ):
            print("\nCorrect!")
        else:
            print("\nIncorrect!")

    def _begin(self, mode: str, /):
        if mode == "res":
            self._guess_res()
        elif mode == "x":
            self._guess_x()
        elif mode == "sign":
            self._guess_sign()

    def _setup_expression(self, /):
        while True:
            self.num1 = random.randint(1, self.MAX_NUMBER)
            self.num2 = random.randint(1, self.MAX_NUMBER)
            self.num3 = random.randint(1, self.MAX_NUMBER)
            self.sign1 = random.choice(self.SIGNS)
            self.sign2 = random.choice(self.SIGNS)

            self._expression = f"{self.num1} {self.sign1} {self.num2} {self.sign2} {self.num3}"

            self.result = eval(self._expression)

            if (0 <= self.result <= self.MAX_RESULT) and (self.result == int(self.result)):
                break

        self.result = int(self.result)

    def _options(self, /):
        self._setup_expression()

        self.window.title("Choose mode")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        Button(
            self.main_frame, text="RES", bd=3, command=lambda: self._begin("res"), font=self._font
        ).pack(**self._pack_kwargs)
        Button(
            self.main_frame, text="X", bd=3, command=lambda: self._begin("x"), font=self._font
        ).pack(**self._pack_kwargs)
        Button(
            self.main_frame, text="SIGN", bd=3, command=lambda: self._begin("sign"), font=self._font
        ).pack(**self._pack_kwargs)

        self.main_frame.pack(**self._pack_kwargs)

    def run(self, /):
        self.window = Tk()
        self.window.geometry("270x170")

        self.window.resizable(False, False)

        self._distance = StringVar()
        self._speed = StringVar()
        self._time = StringVar()

        self.main_frame = Frame(self.window, borderwidth=3)

        self._options()

        self.window.mainloop()


def main():
    guesser = Guesser()
    guesser.run()


if __name__ == "__main__":
    main()
