import tkinter as tk
from tkinter import ttk
import sys

# Import the modules
from cpu_scheduling import CPUSchedulingFrame
from memory_allocation import MemoryAllocationFrame
from page_replacement import PageReplacementFrame

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Operating System Simulator")
        self.geometry("1280x820")
        self.minsize(1000, 680)
        
        self.dark_mode = True
        
        # Container for stacking frames
        self.container = ttk.Frame(self)
        self.container.pack(fill='both', expand=True)
        
        # Grid layout for container
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        
        self._init_theme()
        self._build_main_menu()
        
    def _init_theme(self):
        self.style = ttk.Style(self)
        self.style.theme_use('clam')
        self.apply_theme()

    def apply_theme(self):
        if self.dark_mode:
            bg_color = '#0B1220'
            surface_color = '#111C31'
            card_color = '#15233A'
            fg_color = '#E7EDF8'
            muted_color = '#9AABC5'
            btn_bg = '#1C2C47'
            tree_bg = '#101B2E'
            entry_bg = '#0D1728'
            accent_color = '#4F8CFF'
            purple_color = '#8B6CFF'
            border_color = '#263957'
        else:
            bg_color = '#F3F6FC'
            surface_color = '#FFFFFF'
            card_color = '#FFFFFF'
            fg_color = '#19263B'
            muted_color = '#64748B'
            btn_bg = '#E8EEF8'
            tree_bg = '#FFFFFF'
            entry_bg = '#FFFFFF'
            accent_color = '#356FE5'
            purple_color = '#7554D9'
            border_color = '#D9E2F0'

        self.configure(bg=bg_color)
        self.style.configure('TFrame', background=bg_color)
        self.style.configure('Card.TFrame', background=card_color)
        self.style.configure('Sidebar.TFrame', background=surface_color)
        self.style.configure('HeaderBar.TFrame', background=bg_color)
        self.style.configure('TLabel', background=bg_color, foreground=fg_color)
        self.style.configure('Header.TLabel', font=('Segoe UI', 24, 'bold'), foreground=fg_color)
        self.style.configure('PageTitle.TLabel', font=('Segoe UI', 19, 'bold'), foreground=fg_color)
        self.style.configure('Section.TLabel', font=('Segoe UI', 12, 'bold'), foreground=fg_color)
        self.style.configure('Muted.TLabel', foreground=muted_color, font=('Segoe UI', 10))
        self.style.configure('Eyebrow.TLabel', foreground=accent_color, font=('Segoe UI', 9, 'bold'))
        self.style.configure('BrandMark.TLabel', background=accent_color, foreground='#FFFFFF',
                             font=('Segoe UI', 20, 'bold'))
        self.style.configure('SidebarCaption.TLabel', background=surface_color, foreground=muted_color,
                             font=('Segoe UI', 9, 'bold'))
        self.style.configure('CardTitle.TLabel', background=card_color, foreground=fg_color,
                             font=('Segoe UI', 15, 'bold'))
        self.style.configure('CardMuted.TLabel', background=card_color, foreground=muted_color,
                             font=('Segoe UI', 9))
        self.style.configure('CardDescription.TLabel', background=card_color, foreground=muted_color,
                             font=('Segoe UI', 10))
        self.style.configure('TButton', background=btn_bg, foreground=fg_color,
                             font=('Segoe UI', 10, 'bold'), padding=(14, 9), borderwidth=0)
        self.style.map('TButton', background=[('active', accent_color), ('pressed', purple_color)],
                       foreground=[('active', '#FFFFFF'), ('pressed', '#FFFFFF')])
        self.style.configure('Primary.TButton', background=accent_color, foreground='#FFFFFF',
                             font=('Segoe UI', 10, 'bold'), padding=(16, 10), borderwidth=0)
        self.style.map('Primary.TButton', background=[('active', purple_color), ('pressed', purple_color)])
        self.style.configure('Nav.TButton', background=surface_color, foreground=muted_color,
                             font=('Segoe UI', 10, 'bold'), padding=(14, 11), anchor='w', borderwidth=0)
        self.style.map('Nav.TButton', background=[('active', btn_bg), ('pressed', accent_color)],
                       foreground=[('active', fg_color), ('pressed', '#FFFFFF')])
        
        self.style.configure('TCheckbutton', background=bg_color, foreground=fg_color,
                             font=('Segoe UI', 10))
        self.style.configure('TSpinbox', fieldbackground=entry_bg, foreground=fg_color, background=bg_color)
        self.style.configure('TEntry', fieldbackground=entry_bg, foreground=fg_color,
                             insertcolor=fg_color, padding=8)
        self.style.configure('TCombobox', fieldbackground=entry_bg, foreground=fg_color,
                             background=bg_color, padding=7)
        
        self.style.configure('Treeview', background=tree_bg, foreground=fg_color,
                             fieldbackground=tree_bg, rowheight=31, borderwidth=0,
                             font=('Segoe UI', 10))
        self.style.map('Treeview', background=[('selected', accent_color)],
                       foreground=[('selected', '#FFFFFF')])
        self.style.configure('Treeview.Heading', background=btn_bg, foreground=fg_color,
                             font=('Segoe UI', 9, 'bold'), padding=(8, 9), relief='flat')
        self.style.configure('TNotebook', background=bg_color, borderwidth=0)
        self.style.configure('TNotebook.Tab', background=surface_color, foreground=muted_color,
                             font=('Segoe UI', 10, 'bold'), padding=(15, 9))
        self.style.map('TNotebook.Tab', background=[('selected', accent_color)],
                       foreground=[('selected', '#FFFFFF')])
        self.style.configure('TPanedwindow', background=bg_color)
        self.style.configure('Vertical.TScrollbar', background=surface_color, troughcolor=bg_color,
                             bordercolor=bg_color, arrowcolor=muted_color)
        self.style.configure('MemoryUsed.TLabel', background=accent_color, foreground='#FFFFFF',
                             font=('Segoe UI', 9, 'bold'), padding=7)
        self.style.configure('MemoryFragment.TLabel', background=purple_color, foreground='#FFFFFF',
                             font=('Segoe UI', 9), padding=6)
        self.style.configure('MemoryFree.TLabel', background=btn_bg, foreground=muted_color,
                             font=('Segoe UI', 9, 'bold'), padding=13)
        self.style.configure('FrameSlot.TFrame', background=btn_bg, padding=10)
        self.style.configure('FrameName.TLabel', background=btn_bg, foreground=muted_color,
                             font=('Segoe UI', 8, 'bold'))
        self.style.configure('FrameValue.TLabel', background=btn_bg, foreground=fg_color,
                             font=('Segoe UI', 16, 'bold'))

    def toggle_dark_mode(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()
        for frame in self.frames.values():
            if hasattr(frame, 'reapply_theme'):
                frame.reapply_theme(self.dark_mode)

    def _build_main_menu(self):
        menu_frame = ttk.Frame(self.container)
        menu_frame.grid(row=0, column=0, sticky="nsew")
        menu_frame.grid_rowconfigure(0, weight=1)
        menu_frame.grid_columnconfigure(1, weight=1)
        self.frames['menu'] = menu_frame

        sidebar = ttk.Frame(menu_frame, style='Sidebar.TFrame', padding=(18, 24))
        sidebar.grid(row=0, column=0, sticky='ns')
        ttk.Label(sidebar, text="OS", style='BrandMark.TLabel').pack(fill='x', pady=(0, 5), ipady=9)
        ttk.Label(sidebar, text="SIMULATOR", style='SidebarCaption.TLabel').pack(fill='x', pady=(0, 28))
        ttk.Label(sidebar, text="WORKSPACE", style='SidebarCaption.TLabel').pack(
            anchor='w', padx=8, pady=(0, 9))

        ttk.Button(sidebar, text="  CPU Scheduling", style='Nav.TButton',
                   command=lambda: self.show_frame('cpu')).pack(fill='x', pady=3)
        ttk.Button(sidebar, text="  Memory Allocation", style='Nav.TButton',
                   command=lambda: self.show_frame('memory')).pack(fill='x', pady=3)
        ttk.Button(sidebar, text="  Page Replacement", style='Nav.TButton',
                   command=lambda: self.show_frame('page')).pack(fill='x', pady=3)
        ttk.Button(sidebar, text="Toggle Appearance", command=self.toggle_dark_mode).pack(
            side='bottom', fill='x', pady=(8, 4))
        ttk.Button(sidebar, text="Exit Simulator", command=self.destroy).pack(
            side='bottom', fill='x', pady=4)

        content = ttk.Frame(menu_frame, padding=(38, 34))
        content.grid(row=0, column=1, sticky='nsew')
        content.grid_columnconfigure(0, weight=1)
        ttk.Label(content, text="OPERATING SYSTEMS  /  OVERVIEW", style='Eyebrow.TLabel').pack(anchor='w')
        ttk.Label(content, text="Simulation dashboard", style='Header.TLabel').pack(
            anchor='w', pady=(8, 5))
        ttk.Label(content, text="Explore core operating system concepts through interactive models.",
                  style='Muted.TLabel').pack(anchor='w', pady=(0, 28))

        cards = ttk.Frame(content)
        cards.pack(fill='both', expand=True)
        card_data = (
            ("01", "CPU Scheduling", "Compare process scheduling strategies and inspect execution timelines.",
             "Open CPU scheduler", "cpu", '#4F8CFF'),
            ("02", "Memory Allocation", "See how allocation strategies assign requests to contiguous memory blocks.",
             "Open memory lab", "memory", '#8B6CFF'),
            ("03", "Page Replacement", "Visualize page frames and compare hits and faults across algorithms.",
             "Open page lab", "page", '#37B7C5'),
        )
        for index, (number, title, description, action, frame_name, color) in enumerate(card_data):
            cards.grid_columnconfigure(index, weight=1, uniform='dashboard')
            card = ttk.Frame(cards, style='Card.TFrame', padding=22)
            card.grid(row=0, column=index, sticky='nsew', padx=(0 if index == 0 else 8, 8), pady=4)
            ttk.Label(card, text=number, font=('Segoe UI', 11, 'bold'),
                      foreground=color, background=self.style.lookup('Card.TFrame', 'background')).pack(anchor='w')
            ttk.Label(card, text=title, style='CardTitle.TLabel').pack(anchor='w', pady=(20, 9))
            ttk.Label(card, text=description, style='CardDescription.TLabel',
                      wraplength=220, justify='left').pack(
                          anchor='w', fill='x', pady=(0, 22))
            ttk.Button(card, text=action, style='Primary.TButton',
                       command=lambda name=frame_name: self.show_frame(name)).pack(anchor='w')

        ttk.Label(content, text="Three learning labs  ·  Interactive results  ·  Built for exploration",
                  style='Muted.TLabel').pack(anchor='w', pady=(22, 0))

    def show_frame(self, frame_name):
        if frame_name not in self.frames:
            if frame_name == 'cpu':
                self.frames['cpu'] = CPUSchedulingFrame(self.container, self)
                self.frames['cpu'].grid(row=0, column=0, sticky="nsew")
            elif frame_name == 'memory':
                self.frames['memory'] = MemoryAllocationFrame(self.container, self)
                self.frames['memory'].grid(row=0, column=0, sticky="nsew")
            elif frame_name == 'page':
                self.frames['page'] = PageReplacementFrame(self.container, self)
                self.frames['page'].grid(row=0, column=0, sticky="nsew")
                
        frame = self.frames[frame_name]
        frame.tkraise()

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
