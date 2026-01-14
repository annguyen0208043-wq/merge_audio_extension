import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter.simpledialog import askstring

from services.file_service import FileService
from services.audio_service import AudioService
from services.player_service import PlayerService


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Merge Tool")
        self.root.geometry("950x500")

        self.file_service = FileService()
        self.drag_item = None

        self.build_ui()

    # ================= UI =================
    def build_ui(self):
        # ===== Table =====
        self.tree = ttk.Treeview(
            self.root,
            columns=("stt", "name", "path", "time"),
            show="headings",
            height=12
        )

        self.tree.heading("stt", text="STT")
        self.tree.heading("name", text="Tên file")
        self.tree.heading("path", text="Đường dẫn")
        self.tree.heading("time", text="Thời gian tạo")

        self.tree.column("stt", width=50, anchor="center")
        self.tree.column("name", width=220)
        self.tree.column("path", width=420)
        self.tree.column("time", width=150)

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        # Double click để nghe thử
        self.tree.bind("<Double-1>", self.play_selected)

        # Drag & drop
        self.tree.bind("<ButtonPress-1>", self.on_drag_start)
        self.tree.bind("<B1-Motion>", self.on_drag_motion)

        # ===== Buttons =====
        btn = tk.Frame(self.root)
        btn.pack(pady=5)

        ttk.Button(btn, text="➕ Thêm file", command=self.add_files).grid(row=0, column=0, padx=5)
        ttk.Button(btn, text="❌ Xóa", command=self.delete_file).grid(row=0, column=1, padx=5)
        ttk.Button(btn, text="✏ Đổi tên", command=self.rename_file).grid(row=0, column=2, padx=5)
        ttk.Button(btn, text="🕒 Sắp xếp theo thời gian", command=self.sort_time).grid(row=0, column=3, padx=5)
        ttk.Button(btn, text="🔁 Đảo thứ tự", command=self.reverse).grid(row=0, column=4, padx=5)
        ttk.Button(btn, text="🎧 Gộp file", command=self.merge).grid(row=0, column=5, padx=5)

    # ================= TABLE =================
    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for i, f in enumerate(self.file_service.files, start=1):
            self.tree.insert("", "end", values=(
                i,
                f.display_name,
                f.path,
                f.ctime
            ))

    # ================= ACTIONS =================
    def add_files(self):
        paths = filedialog.askopenfilenames(
            filetypes=[("Audio", "*.mp3 *.aac *.wav *.m4a")]
        )
        if paths:
            self.file_service.add_files(paths)
            self.refresh()

    def delete_file(self):
        sel = self.tree.selection()
        if not sel:
            return
        index = self.tree.index(sel[0])
        self.file_service.delete(index)
        self.refresh()

    def rename_file(self):
        sel = self.tree.selection()
        if not sel:
            return
        index = self.tree.index(sel[0])
        old = self.file_service.files[index].display_name

        new = askstring("Đổi tên", "Tên mới:", initialvalue=old)
        if new:
            self.file_service.rename(index, new)
            self.refresh()

    def sort_time(self):
        self.file_service.sort_by_time()
        self.refresh()

    def reverse(self):
        self.file_service.reverse()
        self.refresh()

    def merge(self):
        out = filedialog.asksaveasfilename(
            defaultextension=".mp3",
            filetypes=[("MP3", "*.mp3")]
        )
        if not out:
            return
        try:
            AudioService.merge(self.file_service.files, out)
            messagebox.showinfo("OK", "🎉 Gộp audio thành công")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

    # ================= AUDIO PREVIEW =================
    def play_selected(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        index = self.tree.index(sel[0])
        PlayerService.play(self.file_service.files[index].path)

    # ================= DRAG & DROP =================
    def on_drag_start(self, event):
        self.drag_item = self.tree.identify_row(event.y)

    def on_drag_motion(self, event):
        row = self.tree.identify_row(event.y)
        if row and row != self.drag_item:
            i1 = self.tree.index(self.drag_item)
            i2 = self.tree.index(row)
            self.file_service.move(i1, i2)
            self.refresh()
            self.drag_item = row
