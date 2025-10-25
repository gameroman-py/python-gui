from typing import Literal, TypedDict

from tkinter import Tk, Button, Entry, Frame, Label, StringVar


class PackKwargs(TypedDict):
    fill: Literal["both"]
    expand: bool
    padx: tuple[Literal[0], Literal[0]]
    pady: tuple[Literal[0], Literal[0]]


class MotionCalculator:
    _pack_kwargs: PackKwargs = {"fill": "both", "expand": True, "padx": (0, 0), "pady": (0, 0)}
    _pack_kwargs_no_expand: PackKwargs = {
        "fill": "both",
        "expand": False,
        "padx": (0, 0),
        "pady": (0, 0),
    }

    def __init__(self, /):
        self._font = ("Courier", 15)

    def _filter_string(self, string: str, /):
        return string.replace("_", "").rstrip(".")

    def _solve(self, /):
        distance = self._filter_string(self._distance.get())
        speed = self._filter_string(self._speed.get())
        time = self._filter_string(self._time.get())

        if speed and time:
            speed = float(speed)
            time = float(time)
            distance = self._calcualte_distance(speed=speed, time=time)
            self.result_label.config(text=f"Distance: {distance}")
        elif distance and time:
            distance = float(distance)
            time = float(time)
            speed = self._calculate_speed(distance=distance, time=time)
            self.result_label.config(text=f"Speed: {speed}")
        elif distance and speed:
            distance = float(distance)
            speed = float(speed)
            time = self._calculate_time(distance=distance, speed=speed)
            self.result_label.config(text=f"Time: {time}")

    def _calcualte_distance(self, /, speed: float, time: float):
        return speed * time

    def _calculate_speed(self, /, distance: float, time: float):
        return distance / time

    def _calculate_time(self, /, distance: float, speed: float):
        return distance / speed

    def _is_valid_number(self, string: str, /):
        if string.count(".") > 1:
            return False

        string = self._filter_string(string)

        if string == "":
            return True

        try:
            return float(string) > 0
        except ValueError:
            return False

    def run(self, /):
        self.window = Tk()
        self.window.geometry("270x170")
        self.window.minsize(width=270, height=170)
        self.window.title("Motion Calculator")

        self._distance = StringVar()
        self._speed = StringVar()
        self._time = StringVar()

        vcmd = (self.window.register(self._is_valid_number), "%P")

        self.main_frame = Frame(self.window, borderwidth=3)

        frame_distance = Frame(self.main_frame)
        Label(frame_distance, text="Distance", width=8, anchor="w", font=self._font).pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        Entry(
            frame_distance,
            validate="all",
            validatecommand=vcmd,
            font=self._font,
            textvariable=self._distance,
        ).pack(**self._pack_kwargs)
        frame_distance.pack(**self._pack_kwargs)

        frame_speed = Frame(self.main_frame)
        Label(frame_speed, text="Speed", width=8, anchor="w", font=self._font).pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        Entry(
            frame_speed,
            validate="all",
            validatecommand=vcmd,
            font=self._font,
            textvariable=self._speed,
        ).pack(**self._pack_kwargs)
        frame_speed.pack(**self._pack_kwargs)

        frame_time = Frame(self.main_frame)
        Label(frame_time, text="Time", width=8, anchor="w", font=self._font).pack(
            **self._pack_kwargs_no_expand, side="left"
        )
        Entry(
            frame_time,
            validate="all",
            validatecommand=vcmd,
            font=self._font,
            textvariable=self._time,
        ).pack(**self._pack_kwargs)
        frame_time.pack(**self._pack_kwargs)

        Button(self.main_frame, text="SOLVE", bd=3, command=self._solve, font=self._font).pack(
            **self._pack_kwargs
        )
        self.result_label = Label(self.main_frame, font=self._font)
        self.result_label.pack(**self._pack_kwargs)

        self.main_frame.pack(**self._pack_kwargs)

        self.window.mainloop()


def main():
    motionCalculator = MotionCalculator()
    motionCalculator.run()


if __name__ == "__main__":
    main()
