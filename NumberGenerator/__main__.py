from typing import Literal, TypedDict

from tkinter import Tk, Button, Entry, Frame, Label, Checkbutton, BooleanVar

from random import randint


class PackKwargs(TypedDict):
    fill: Literal["both"]
    expand: bool
    padx: tuple[Literal[0], Literal[0]]
    pady: tuple[Literal[0], Literal[0]]


class NumberGenerator:
    _pack_kwargs: PackKwargs = {"fill": "both", "expand": True, "padx": (0, 0), "pady": (0, 0)}
    _pack_kwargs_no_expand: PackKwargs = {
        "fill": "both",
        "expand": False,
        "padx": (0, 0),
        "pady": (0, 0),
    }

    def __init__(self, /):
        self._font = ("Courier", 15)

        self.min_number: int = 1
        self.max_number: int = 100
        self.row: int = 1
        self.repeat: bool = True

        self.result: str = ""

        self.separator: str = ", "
        self.autoresize: bool = True
        self.num: int = 4
        self.max_row: int = 30

    def _valid_integer(self, string: str, /):
        if string in ("-", ""):
            return True

        try:
            x = int(string)
            return -int(10 ** (self.num - 1) - 1) <= x <= int(10**self.num - 1)
        except ValueError:
            return False
        else:
            return True

    def _generate(self, /):
        try:
            self.min_number = int(self.entry_from.get())
        except ValueError:
            self.entry_from.delete(0, "end")
            self.entry_from.insert("end", "0")
            self.min_number = 0

        try:
            self.max_number = int(self.entry_to.get())
            if self.min_number > self.max_number:
                self.min_number, self.max_number = self.max_number, self.min_number
        except ValueError:
            self.entry_to.delete(0, "end")
            self.entry_to.insert("end", f"{self.min_number}")
            self.max_number = self.min_number

        self.repeat = self.repeat_var.get()

        try:
            self.row = int(self.entry_row.get())
        except ValueError:
            self.entry_row.delete(0, "end")
            self.entry_row.insert("end", "1")
            self.row = 1
        else:
            if self.row > self.max_row:
                self.entry_row.delete(0, "end")
                self.entry_row.insert("end", f"{self.max_row}")
                self.row = self.max_row
            if (not self.repeat) and (self.row > self.max_number - self.min_number + 1):
                self.entry_row.delete(0, "end")
                self.row = self.max_number - self.min_number + 1
                self.entry_row.insert("end", f"{self.row}")
            if self.row < 1:
                self.entry_row.delete(0, "end")
                self.entry_row.insert("end", "1")
                self.row = 1

        numbers: list[str] = []

        for _ in range(self.row):
            while True:
                num = randint(self.min_number, self.max_number)
                if self.repeat or (str(num) not in numbers):
                    break
            numbers.append(str(num))

        self.result = self.separator.join(numbers)

        if self.autoresize:
            width = int(max(275, len(self.result) * 8.1 + 50))
            self.window.geometry(f"{width}x220")

        self.result_label.config(text=self.result)

    def _information(self, /):
        self.window.title("Information")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        Label(self.main_frame, text="Some text").pack(**self._pack_kwargs)

        self.main_frame.pack(**self._pack_kwargs)

    def _default_settings(self, /):
        self.entry_separator.delete(0, "end")
        self.entry_separator.insert("end", ", ")

        self.autoresize_var.set(True)

        self._apply_settings()

    def _apply_settings(self, /):
        self.separator = self.entry_separator.get()

        try:
            self.num = int(self.entry_max_number.get())
        except ValueError:
            self.entry_max_number.delete(0, "end")
            self.entry_max_number.insert("end", "4")
            self.num = 4
        else:
            if self.num > 7:
                self.entry_max_number.delete(0, "end")
                self.entry_max_number.insert("end", "7")
                self.num = 7
            if self.num < 2:
                self.entry_max_number.delete(0, "end")
                self.entry_max_number.insert("end", "2")
                self.num = 2

        try:
            self.max_row = int(self.entry_max_row.get())
        except ValueError:
            self.entry_max_row.delete(0, "end")
            self.entry_max_row.insert("end", "30")
            self.max_row = 30
        else:
            if self.max_row > 200:
                self.entry_max_row.delete(0, "end")
                self.entry_max_row.insert("end", "200")
                self.max_row = 200
            if self.max_row < 1:
                self.entry_max_row.delete(0, "end")
                self.entry_max_row.insert("end", "1")
                self.max_row = 1

        autoresize = self.autoresize_var.get()
        if autoresize != self.autoresize:
            self.autoresize = autoresize
            self.window.resizable(not autoresize, not autoresize)

    def _settings(self, /):
        self.window.title("Settings")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        separator_frame = Frame(self.main_frame)
        Label(separator_frame, text="Separator", width=8, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        self.entry_separator = Entry(separator_frame)
        self.entry_separator.insert("end", self.separator)
        self.entry_separator.pack(**self._pack_kwargs)
        separator_frame.pack(**self._pack_kwargs)

        max_number_frame = Frame(self.main_frame)
        Label(max_number_frame, text="Max num", width=8, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        self.entry_max_number = Entry(max_number_frame)
        self.entry_max_number.insert("end", str(self.num))
        self.entry_max_number.pack(**self._pack_kwargs)
        max_number_frame.pack(**self._pack_kwargs)

        max_row_frame = Frame(self.main_frame)
        Label(max_row_frame, text="Max row", width=8, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        self.entry_max_row = Entry(max_row_frame)
        self.entry_max_row.insert("end", str(self.max_row))
        self.entry_max_row.pack(**self._pack_kwargs)
        max_row_frame.pack(**self._pack_kwargs)

        autoresize_frame = Frame(self.main_frame)
        Label(autoresize_frame, text="Resize automatically?").pack(**self._pack_kwargs, side="left")
        self.autoresize_var = BooleanVar(value=self.autoresize)
        Checkbutton(autoresize_frame, state="active", variable=self.autoresize_var).pack(
            **self._pack_kwargs
        )
        autoresize_frame.pack(**self._pack_kwargs)

        Button(self.main_frame, text="Apply settings", command=self._apply_settings).pack(
            **self._pack_kwargs
        )
        Button(
            self.main_frame, text="Restore default settings", command=self._default_settings
        ).pack(**self._pack_kwargs)

        self.main_frame.pack(**self._pack_kwargs)

    def _home(self, /):
        self.window.title("Home")

        self.main_frame.destroy()
        self.main_frame = Frame(self.window, borderwidth=3)

        frame_from = Frame(self.main_frame)
        Label(frame_from, text="From", width=5, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        self.entry_from = Entry(frame_from, validate="all", validatecommand=self.vcmd)
        self.entry_from.insert("end", f"{self.min_number}")
        self.entry_from.pack(**self._pack_kwargs)
        frame_from.pack(**self._pack_kwargs)

        frame_to = Frame(self.main_frame)
        Label(frame_to, text="To", width=5, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        self.entry_to = Entry(frame_to, validate="all", validatecommand=self.vcmd)
        self.entry_to.insert("end", f"{self.max_number}")
        self.entry_to.pack(**self._pack_kwargs)
        frame_to.pack(**self._pack_kwargs)

        frame_row = Frame(self.main_frame)
        Label(frame_row, text="Number of values to generate", width=23, anchor="w").pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        self.entry_row = Entry(frame_row, validate="all", validatecommand=self.vcmd)
        self.entry_row.insert("end", f"{self.row}")
        self.entry_row.pack(**self._pack_kwargs)
        frame_row.pack(**self._pack_kwargs)

        frame_repeat = Frame(self.main_frame)
        Label(frame_repeat, text="Allow repetitions?").pack(**self._pack_kwargs, side="left")
        self.repeat_var = BooleanVar(value=self.repeat)
        Checkbutton(frame_repeat, state="active", variable=self.repeat_var).pack(
            **self._pack_kwargs
        )
        frame_repeat.pack(**self._pack_kwargs)

        Button(self.main_frame, text="GENERATE", bd=3, command=self._generate).pack(
            **self._pack_kwargs
        )
        self.result_label = Label(self.main_frame, text=f"{self.result}", font=("Courier", 10))
        self.result_label.pack(**self._pack_kwargs)

        self.main_frame.pack(**self._pack_kwargs)

    def run(self, /):
        self.window = Tk()
        self.window.geometry("275x220")

        self.window.resizable(False, False)

        self.vcmd = (self.window.register(self._valid_integer), "%P")

        top_frame = Frame(self.window, borderwidth=1)
        Button(top_frame, width=3, text="🏠", font=self._font, command=self._home).pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        Label(top_frame).pack(**self._pack_kwargs, side="left")
        Button(top_frame, width=3, text="⚙", font=self._font, command=self._settings).pack(
            **self._pack_kwargs_no_expand, side="right"
        )
        Button(top_frame, width=3, text="❓", font=self._font, command=self._information).pack(
            **self._pack_kwargs_no_expand, side="right"
        )
        top_frame.pack(**self._pack_kwargs_no_expand, ipady=2)

        Frame(self.window, bg="red", height=3).pack(**self._pack_kwargs_no_expand)

        self.main_frame = Frame(self.window)

        self._home()

        self.window.mainloop()


def main():
    num_gen = NumberGenerator()
    num_gen.run()


if __name__ == "__main__":
    main()
