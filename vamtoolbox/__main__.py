import tkinter as tk
# from tkinter import ttk, filedialog, messagebox
from dataclasses import dataclass
from typing import final

#
# @dataclass
# class AppConfig:
#     """Data container to pass UI values to your library."""
#
#     stl_path: str
#     save_path: str
#     rotation_vel: float
#     height: float
#     vial_correction: bool
#     method: str
#     filter_type: str  # Renamed from 'filter' to avoid shadowing built-in
#     use_cuda: bool
#     iterations: int
#     angles: int
#     d_h: float
#     d_l: float
#     learning_rate: float
#     vial_width: int
#     screen_size: tuple[int, int]
#     refractive_index: float
#     throw_ratio: float
#
# @final
# class App(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         print("finished super init")
#         self.title("VAMToolbox")
#         self.geometry("500x850")
#
#         # --- Member Variables (Explicit Types) ---
#         # I/O
#         self.stl_path = tk.StringVar()
#         self.save_path = tk.StringVar()
#
#         # Video
#         self.rotation_vel = tk.DoubleVar(value=1.0)
#         self.height = tk.DoubleVar(value=10.0)
#         self.vial_correction = tk.BooleanVar(value=False)
#
#         # Optimization
#         self.method = tk.StringVar(value="OSMO")
#         self.filter_type = tk.StringVar(value="hanning")
#         self.use_cuda = tk.BooleanVar(value=True)
#         self.iterations = tk.IntVar(value=100)
#         self.angles = tk.IntVar(value=360)
#         self.d_h = tk.DoubleVar(value=0.5)
#         self.d_l = tk.DoubleVar(value=0.1)
#         self.learning_rate = tk.DoubleVar(value=0.001)
#
#         # Vial Correction
#         self.vial_width = tk.IntVar(value=20)
#         self.screen_size_w = tk.IntVar(value=1920)
#         self.screen_size_h = tk.IntVar(value=1080)
#         self.refractive_index = tk.DoubleVar(value=1.5)
#         self.throw_ratio = tk.DoubleVar(value=1.2)
#
#         self._setup_ui()
#
#     def _setup_ui(self):
#         container = ttk.Frame(self, padding="10")
#         container.pack(fill="both", expand=True)
#
#         # --- Input/Output ---
#         io_frame = ttk.LabelFrame(container, text="Input/Output", padding="10")
#         io_frame.pack(fill="x", pady=5)
#         self._add_file_row(io_frame, "STL File:", self.stl_path, "open")
#         self._add_file_row(io_frame, "Save Location:", self.save_path, "save")
#
#         # --- Video ---
#         v_frame = ttk.LabelFrame(container, text="Video Configuration", padding="10")
#         v_frame.pack(fill="x", pady=5)
#         self._add_entry(v_frame, "Rotation Velocity:", self.rotation_vel)
#         self._add_entry(v_frame, "Height:", self.height)
#         ttk.Checkbutton(
#             v_frame,
#             text="Enable Vial Correction",
#             variable=self.vial_correction,
#             command=self._toggle_vial_visibility,
#         ).pack(anchor="w", pady=5)
#
#         # --- Optimization ---
#         opt_frame = ttk.LabelFrame(container, text="Optimization", padding="10")
#         opt_frame.pack(fill="x", pady=5)
#         self._add_dropdown(opt_frame, "Method:", self.method, ["OSMO", "SART", "FBP"])
#         self._add_dropdown(
#             opt_frame, "Filter:", self.filter_type, ["hanning", "hamming", "ram-lak"]
#         )
#         ttk.Checkbutton(opt_frame, text="Use CUDA", variable=self.use_cuda).pack(
#             anchor="w"
#         )
#         self._add_entry(opt_frame, "Iterations:", self.iterations)
#         self._add_entry(opt_frame, "Angles:", self.angles)
#         self._add_entry(opt_frame, "d_h:", self.d_h)
#         self._add_entry(opt_frame, "d_l:", self.d_l)
#         self._add_entry(opt_frame, "Learning Rate:", self.learning_rate)
#
#         # --- Vial Correction (Conditional Frame) ---
#         self.vial_frame = ttk.LabelFrame(
#             container, text="Vial Correction Parameters", padding="10"
#         )
#         self._add_entry(self.vial_frame, "Vial Width:", self.vial_width)
#
#         # Special row for pair of ints
#         pair_f = ttk.Frame(self.vial_frame)
#         pair_f.pack(fill="x", pady=2)
#         ttk.Label(pair_f, text="Screen Size (WxH):", width=20).pack(side="left")
#         ttk.Entry(pair_f, textvariable=self.screen_size_h, width=8).pack(side="right")
#         ttk.Entry(pair_f, textvariable=self.screen_size_w, width=8).pack(
#             side="right", padx=5
#         )
#
#         self._add_entry(self.vial_frame, "Refractive Index:", self.refractive_index)
#         self._add_entry(self.vial_frame, "Throw Ratio:", self.throw_ratio)
#
#         # Action
#         ttk.Button(container, text="Execute", command=self.on_run_clicked).pack(pady=20)
#
#     # --- UI Helpers ---
#     def _add_file_row(
#         self, parent: tk.Widget, label: str, var: tk.StringVar, mode: str
#     ):
#         f = ttk.Frame(parent)
#         f.pack(fill="x", pady=2)
#         ttk.Label(f, text=label, width=15).pack(side="left")
#         ttk.Entry(f, textvariable=var).pack(side="left", fill="x", expand=True, padx=5)
#
#         def cmd():
#             var.set(
#                 filedialog.askopenfilename()
#                 if mode == "open"
#                 else filedialog.asksaveasfilename()
#             )
#
#         ttk.Button(f, text="...", width=3, command=cmd).pack(side="right")
#
#     def _add_entry(self, parent: tk.Widget, label: str, var: tk.Variable):
#         f = ttk.Frame(parent)
#         f.pack(fill="x", pady=2)
#         ttk.Label(f, text=label, width=20).pack(side="left")
#         ttk.Entry(f, textvariable=var).pack(side="right", fill="x", expand=True)
#
#     def _add_dropdown(
#         self, parent: tk.Widget, label: str, var: tk.StringVar, options: list[str]
#     ):
#         f = ttk.Frame(parent)
#         f.pack(fill="x", pady=2)
#         ttk.Label(f, text=label, width=20).pack(side="left")
#         ttk.OptionMenu(f, var, options[0], *options).pack(
#             side="right", fill="x", expand=True
#         )
#
#     def _toggle_vial_visibility(self):
#         if self.vial_correction.get():
#             self.vial_frame.pack(fill="x", pady=5)
#         else:
#             self.vial_frame.forget()
#
#     def on_run_clicked(self):
#         """Collects data into AppConfig and triggers business logic."""
#         try:
#             config = AppConfig(
#                 stl_path=self.stl_path.get(),
#                 save_path=self.save_path.get(),
#                 rotation_vel=self.rotation_vel.get(),
#                 height=self.height.get(),
#                 vial_correction=self.vial_correction.get(),
#                 method=self.method.get(),
#                 filter_type=self.filter_type.get(),
#                 use_cuda=self.use_cuda.get(),
#                 iterations=self.iterations.get(),
#                 angles=self.angles.get(),
#                 d_h=self.d_h.get(),
#                 d_l=self.d_l.get(),
#                 learning_rate=self.learning_rate.get(),
#                 vial_width=self.vial_width.get(),
#                 screen_size=(self.screen_size_w.get(), self.screen_size_h.get()),
#                 refractive_index=self.refractive_index.get(),
#                 throw_ratio=self.throw_ratio.get(),
#             )
#             self.run_process(config)
#         except tk.TclError as e:
#             _res = messagebox.showerror(
#                 "Input Error", f"Please check your numeric inputs.\n{e}"
#             )
#
#     def run_process(self, config: AppConfig):
#         """Standard hook for your library code."""
#         print(f"Executing with method: {config.method}")
#         print(f"STL Path: {config.stl_path}")
#         # Your library call goes here:
#         # my_library.start(config)
#         _res = messagebox.showinfo("Success", "Configuration passed to library.")


if __name__ == "__main__":
    tk = tk.Tk()
    tk.mainloop()
    # app = App()
    # print("created app")
    # app.mainloop()
