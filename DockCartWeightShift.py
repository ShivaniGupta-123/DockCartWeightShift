import tkinter as tk

class DockCartWeightShift(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Dock Cart Weight Shift [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.left_boxes = 2
        self.right_boxes = 2

        self._build_ui()
        self._refresh_cart()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Dock Cart Weight Shift Lab", font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Shift cargo boxes on the dock cart platform to maintain a balanced tilt indicator.", font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(container, width=440, height=360, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)

        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Cart Controls", font=("Segoe UI", 11, "bold"), fg="#1E293B", bg="white").pack(anchor="w", padx=16, pady=16)

        btn_row = tk.Frame(right_panel, bg="white")
        btn_row.pack(padx=16, pady=10)

        tk.Button(btn_row, text="Move Box Left \u2b05\ufe0f", command=lambda: self._shift(-1), bg="#3B82F6", fg="white", font=("Segoe UI", 9, "bold"), relief=tk.FLAT, padx=8, pady=6, cursor="hand2").pack(side=tk.LEFT, padx=4)
        tk.Button(btn_row, text="Move Box Right \u27a1\ufe0f", command=lambda: self._shift(1), bg="#10B981", fg="white", font=("Segoe UI", 9, "bold"), relief=tk.FLAT, padx=8, pady=6, cursor="hand2").pack(side=tk.LEFT, padx=4)

        self.status_lbl = tk.Label(right_panel, text="Status: Cart balanced.", font=("Segoe UI", 9, "bold"), fg="#10B981", bg="white", wraplength=260, justify="left")
        self.status_lbl.pack(anchor="w", padx=16, pady=15)

    def _shift(self, dir_val):
        if dir_val == -1 and self.right_boxes > 0:
            self.right_boxes -= 1
            self.left_boxes += 1
        elif dir_val == 1 and self.left_boxes > 0:
            self.left_boxes -= 1
            self.right_boxes += 1
        self._refresh_cart()

    def _refresh_cart(self):
        c = self.canvas
        c.delete("all")

        diff = self.right_boxes - self.left_boxes
        tilt = diff * 4

        # Draw Tilting Platform
        c.create_polygon(120, 200 + tilt, 320, 200 - tilt, 300, 225 - tilt, 140, 225 + tilt, fill="#64748B", outline="")
        # Wheels
        c.create_oval(160, 225 - tilt, 190, 255 - tilt, fill="#1E293B")
        c.create_oval(250, 225 - tilt, 280, 255 - tilt, fill="#1E293B")

        c.create_text(220, 60, text=f"Left Side Boxes: {self.left_boxes} | Right Side Boxes: {self.right_boxes}", font=("Segoe UI", 10, "bold"), fill="#1E293B")

        if self.left_boxes == self.right_boxes:
            self.status_lbl.config(text="\uD83C\uDF89 Cart perfectly balanced!", fg="#10B981")
        else:
            self.status_lbl.config(text="\u26a0\ufe0f Cart unbalanced! Shift boxes to level.", fg="#EF4444")

if __name__ == "__main__":
    DockCartWeightShift().mainloop()
