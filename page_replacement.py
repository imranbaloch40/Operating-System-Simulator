import tkinter as tk
from tkinter import ttk, messagebox

class PageReplacementFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self._build_ui()

    def _build_ui(self):
        # Top Bar
        top_bar = ttk.Frame(self, style='HeaderBar.TFrame')
        top_bar.pack(fill='x', padx=24, pady=(18, 8))
        
        btn_back = ttk.Button(top_bar, text="← Back to Menu", command=lambda: self.controller.show_frame('menu'))
        btn_back.pack(side='left')
        
        lbl_title = ttk.Label(top_bar, text="Page Replacement", style='PageTitle.TLabel')
        lbl_title.pack(side='left', padx=20)

        input_frame = ttk.Frame(self, style='Card.TFrame', padding=18)
        input_frame.pack(fill='x', padx=24, pady=(8, 12))

        ttk.Label(input_frame, text="Frame Size:").grid(row=0, column=0, sticky='w', pady=7, padx=(0, 10))
        self.entry_frames = ttk.Entry(input_frame, width=10)
        self.entry_frames.insert(0, "3")
        self.entry_frames.grid(row=0, column=1, pady=7, padx=5, sticky='w')

        ttk.Label(input_frame, text="Reference String (comma-separated):").grid(
            row=1, column=0, sticky='w', pady=7, padx=(0, 10))
        self.entry_refs = ttk.Entry(input_frame, width=70)
        self.entry_refs.insert(0, "7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2")
        self.entry_refs.grid(row=1, column=1, pady=7, padx=5, sticky='ew')

        ttk.Button(input_frame, text="Simulate All", style='Primary.TButton',
                   command=self.simulate).grid(row=2, column=1, sticky='w', pady=(10, 0), padx=5)
        input_frame.grid_columnconfigure(1, weight=1)

        # Notebook for the 3 tables
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both', expand=True, padx=24, pady=(0, 20))

        self.fifo_frame = ttk.Frame(self.notebook)
        self.opt_frame = ttk.Frame(self.notebook)
        self.lru_frame = ttk.Frame(self.notebook)

        self.notebook.add(self.fifo_frame, text="FIFO")
        self.notebook.add(self.opt_frame, text="Optimal")
        self.notebook.add(self.lru_frame, text="LRU")

        self.fifo_tree = None
        self.opt_tree = None
        self.lru_tree = None
        self.frame_visuals = {}
        
        self.fifo_lbl = ttk.Label(self.fifo_frame, font=("Segoe UI", 12, "bold"))
        self.fifo_lbl.pack(pady=5)
        self.opt_lbl = ttk.Label(self.opt_frame, font=("Segoe UI", 12, "bold"))
        self.opt_lbl.pack(pady=5)
        self.lru_lbl = ttk.Label(self.lru_frame, font=("Segoe UI", 12, "bold"))
        self.lru_lbl.pack(pady=5)

    def _create_tree(self, parent_frame, frames_count):
        columns = ["ref"] + [f"f{i+1}" for i in range(frames_count)] + ["status"]
        visual_panel = ttk.Frame(parent_frame, style='Card.TFrame', padding=12)
        visual_panel.pack(fill='x', padx=14, pady=(12, 8))
        ttk.Label(visual_panel, text="CURRENT PAGE-FRAME STATE", style='Eyebrow.TLabel').pack(
            anchor='w', pady=(0, 9))
        slots_frame = ttk.Frame(visual_panel, style='Card.TFrame')
        slots_frame.pack(fill='x')
        self.frame_visuals[parent_frame] = (visual_panel, slots_frame, frames_count)

        tree = ttk.Treeview(parent_frame, columns=columns, show="headings", height=10)
        
        tree.heading("ref", text="Reference")
        tree.column("ref", width=80, anchor='center')
        
        for i in range(frames_count):
            tree.heading(f"f{i+1}", text=f"Frame {i+1}")
            tree.column(f"f{i+1}", width=80, anchor='center')
            
        tree.heading("status", text="Status")
        tree.column("status", width=100, anchor='center')
        
        tree.pack(fill='both', expand=True, side='left')
        
        scrollbar = ttk.Scrollbar(parent_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        
        tree.tag_configure(
            'hit',
            background='#173B3D' if self.controller.dark_mode else '#DDF5EE',
            foreground='#A8F0D8' if self.controller.dark_mode else '#216B58'
        )
        tree.tag_configure(
            'miss',
            background='#482A3A' if self.controller.dark_mode else '#FCE4E8',
            foreground='#FFD6DF' if self.controller.dark_mode else '#8D3348'
        )
        
        return tree

    def _update_frame_visual(self, parent_frame, tree):
        visual = self.frame_visuals.get(parent_frame)
        if not visual:
            return
        _, slots_frame, frames_count = visual
        for widget in slots_frame.winfo_children():
            widget.destroy()

        children = tree.get_children()
        if not children:
            return
        values = tree.item(children[-1], 'values')
        frame_values = values[1:1 + frames_count]
        for index, value in enumerate(frame_values):
            slots_frame.grid_columnconfigure(index, weight=1, uniform='page-frames')
            slot = ttk.Frame(slots_frame, style='FrameSlot.TFrame')
            slot.grid(row=0, column=index, sticky='nsew', padx=4)
            ttk.Label(slot, text=f"FRAME {index + 1}", style='FrameName.TLabel').pack()
            ttk.Label(slot, text=str(value) if value != "-" else "Empty",
                      style='FrameValue.TLabel').pack(pady=(3, 0))

    def reapply_theme(self, dark_mode):
        for tree in (self.fifo_tree, self.opt_tree, self.lru_tree):
            if tree is None:
                continue
            tree.tag_configure(
                'hit',
                background='#173B3D' if dark_mode else '#DDF5EE',
                foreground='#A8F0D8' if dark_mode else '#216B58'
            )
            tree.tag_configure(
                'miss',
                background='#482A3A' if dark_mode else '#FCE4E8',
                foreground='#FFD6DF' if dark_mode else '#8D3348'
            )

    def simulate(self):
        try:
            frames_count = int(self.entry_frames.get().strip())
            if frames_count <= 0: raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive integer for frame size.")
            return

        try:
            refs = [int(x.strip()) for x in self.entry_refs.get().split(",") if x.strip()]
        except ValueError:
            messagebox.showerror("Error", "Please enter valid integers separated by commas for reference string.")
            return

        if not refs:
            messagebox.showerror("Error", "Reference string cannot be empty.")
            return

        # Destroy old trees
        for parent_frame, visual in list(self.frame_visuals.items()):
            visual[0].destroy()
        self.frame_visuals.clear()
        for widget in self.fifo_frame.winfo_children():
            if isinstance(widget, ttk.Treeview) or isinstance(widget, ttk.Scrollbar): widget.destroy()
        for widget in self.opt_frame.winfo_children():
            if isinstance(widget, ttk.Treeview) or isinstance(widget, ttk.Scrollbar): widget.destroy()
        for widget in self.lru_frame.winfo_children():
            if isinstance(widget, ttk.Treeview) or isinstance(widget, ttk.Scrollbar): widget.destroy()

        self.fifo_tree = self._create_tree(self.fifo_frame, frames_count)
        self.opt_tree = self._create_tree(self.opt_frame, frames_count)
        self.lru_tree = self._create_tree(self.lru_frame, frames_count)

        n = len(refs)

        def get_row_values(ref, current_frames, status):
            # Pad with hyphens if frames are empty
            padded_frames = list(current_frames) + ["-"] * (frames_count - len(current_frames))
            return [ref] + padded_frames + [status]

        # 1. FIFO
        fifo_frames = []
        fifo_faults = 0
        fifo_hits = 0
        
        for r in refs:
            status = ""
            if r in fifo_frames:
                fifo_hits += 1
                status = "Hit"
            else:
                fifo_faults += 1
                status = "Miss"
                if len(fifo_frames) < frames_count:
                    fifo_frames.append(r)
                else:
                    fifo_frames.pop(0)
                    fifo_frames.append(r)
            
            tag = 'hit' if status == "Hit" else 'miss'
            self.fifo_tree.insert("", "end", values=get_row_values(r, fifo_frames, status), tags=(tag,))
            
        self.fifo_lbl.config(text=f"FIFO - Faults: {fifo_faults} | Hits: {fifo_hits} | Hit Ratio: {(fifo_hits/n)*100:.2f}%")
        self._update_frame_visual(self.fifo_frame, self.fifo_tree)

        # 2. Optimal
        opt_frames = []
        opt_faults = 0
        opt_hits = 0
        
        for i, r in enumerate(refs):
            status = ""
            if r in opt_frames:
                opt_hits += 1
                status = "Hit"
            else:
                opt_faults += 1
                status = "Miss"
                if len(opt_frames) < frames_count:
                    opt_frames.append(r)
                else:
                    farthest_idx = -1
                    farthest_page_idx = -1
                    for j, f in enumerate(opt_frames):
                        try:
                            next_use = refs[i+1:].index(f)
                        except ValueError:
                            next_use = float('inf')
                            
                        if next_use > farthest_idx:
                            farthest_idx = next_use
                            farthest_page_idx = j
                            
                    opt_frames.pop(farthest_page_idx)
                    opt_frames.append(r)
                    
            tag = 'hit' if status == "Hit" else 'miss'
            self.opt_tree.insert("", "end", values=get_row_values(r, opt_frames, status), tags=(tag,))

        self.opt_lbl.config(text=f"Optimal - Faults: {opt_faults} | Hits: {opt_hits} | Hit Ratio: {(opt_hits/n)*100:.2f}%")
        self._update_frame_visual(self.opt_frame, self.opt_tree)

        # 3. LRU
        lru_frames = []
        lru_faults = 0
        lru_hits = 0
        
        for r in refs:
            status = ""
            if r in lru_frames:
                lru_hits += 1
                status = "Hit"
                lru_frames.remove(r)
                lru_frames.append(r)
            else:
                lru_faults += 1
                status = "Miss"
                if len(lru_frames) < frames_count:
                    lru_frames.append(r)
                else:
                    lru_frames.pop(0)
                    lru_frames.append(r)
                    
            tag = 'hit' if status == "Hit" else 'miss'
            self.lru_tree.insert("", "end", values=get_row_values(r, lru_frames, status), tags=(tag,))

        self.lru_lbl.config(text=f"LRU - Faults: {lru_faults} | Hits: {lru_hits} | Hit Ratio: {(lru_hits/n)*100:.2f}%")
        self._update_frame_visual(self.lru_frame, self.lru_tree)
