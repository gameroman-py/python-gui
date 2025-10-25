from typing import Literal, TypedDict

from tkinter import Tk, Button, Entry, Frame, Label, DoubleVar

import random


class PackKwargs(TypedDict):
    fill: Literal["both"]
    expand: Literal[True]
    padx: tuple[Literal[0], Literal[0]]
    pady: tuple[Literal[0], Literal[0]]


class Casino:
    type MODE = Literal[1, 2, 3]

    _pack_kwargs: PackKwargs = {"fill": "both", "expand": True, "padx": (0, 0), "pady": (0, 0)}

    def __init__(self, /):
        self._font = ("Courier", 15)

    def _mode(self, n: MODE):
        self.window.title("Casino")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        balance = self.balance.get()
        Label(self.main_frame, text=f"Balance: ${balance:.2f}", font=self._font).pack(
            **self._pack_kwargs
        )

        self.bet_input = Entry(self.main_frame, font=self._font)
        self.bet_input.pack(**self._pack_kwargs)

        Button(
            self.main_frame, text="Submit", bd=3, command=lambda: self._submit(n), font=self._font
        ).pack(**self._pack_kwargs)

        self.main_frame.pack(**self._pack_kwargs)

    def _submit(self, mode: MODE):
        try:
            bet = float(self.bet_input.get())
        except ValueError:
            return

        balance = self.balance.get()

        if bet <= 0 or bet > balance:
            return

        match mode:
            case 1:
                balance += bet * random.randint(-1, 1)
            case 2:
                x = 2
                if random.randint(1, x) == random.randint(1, x):
                    balance += bet * (x - 1)
                else:
                    balance -= bet
            case 3:
                balance += bet * (random.random() - random.random())

        self.window.title("Casino")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        self.balance.set(balance)

        self._options()

    def _options(self, /):
        self.window.title("Choose mode")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        balance = self.balance.get()
        Label(self.main_frame, text=f"Balance: ${balance:.2f}", font=self._font).pack(
            **self._pack_kwargs
        )
        Button(
            self.main_frame, text="Mode 1", bd=3, command=lambda: self._mode(1), font=self._font
        ).pack(**self._pack_kwargs)
        Button(
            self.main_frame, text="Mode 2", bd=3, command=lambda: self._mode(2), font=self._font
        ).pack(**self._pack_kwargs)
        Button(
            self.main_frame, text="Mode 3", bd=3, command=lambda: self._mode(3), font=self._font
        ).pack(**self._pack_kwargs)

        self.main_frame.pack(**self._pack_kwargs)

    def run(self, /):
        self.window = Tk()
        self.window.geometry("270x170")

        self.window.resizable(False, False)

        self.balance = DoubleVar()
        self.balance.set(1000)

        self.main_frame = Frame(self.window, borderwidth=3)

        self._options()

        self.window.mainloop()


def main():
    casino = Casino()
    casino.run()


if __name__ == "__main__":
    main()
