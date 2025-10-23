"""Menu bar and toolbar for the IDE"""

import tkinter as tk
from tkinter import filedialog, messagebox

class MenuBar:
    """Menu bar for the IDE"""
    
    def __init__(self, master, app):
        self.master = master
        self.app = app
        
        self.menubar = tk.Menu(master)
        master.configure(menu=self.menubar)
        
        self.create_file_menu()
        self.create_edit_menu()
        self.create_run_menu()
        self.create_settings_menu()
    
    def create_file_menu(self):
        """Create File menu"""
        file_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="File", menu=file_menu)
        
        file_menu.add_command(label="New", command=self.app.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Open", command=self.app.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.app.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.app.save_file_as, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.app.quit)
    
    def create_edit_menu(self):
        """Create Edit menu"""
        edit_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Edit", menu=edit_menu)
        
        edit_menu.add_command(label="Undo", command=lambda: self.app.editor.edit_undo(), accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=lambda: self.app.editor.edit_redo(), accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=lambda: self.app.editor.event_generate("<<Cut>>"), accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=lambda: self.app.editor.event_generate("<<Copy>>"), accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=lambda: self.app.editor.event_generate("<<Paste>>"), accelerator="Ctrl+V")
    
    def create_run_menu(self):
        """Create Run menu"""
        run_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Run", menu=run_menu)
        
        run_menu.add_command(label="Run Code", command=self.app.run_code, accelerator="F5")
        run_menu.add_command(label="Stop", command=self.app.stop_execution)
        run_menu.add_separator()
        run_menu.add_command(label="Clear Console", command=lambda: self.app.console.clear())
    
    def create_settings_menu(self):
        """Create Settings menu"""
        settings_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Settings", menu=settings_menu)
        
        theme_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label="Theme", menu=theme_menu)
        theme_menu.add_command(label="Dark", command=lambda: self.app.set_theme("dark"))
        theme_menu.add_command(label="Light", command=lambda: self.app.set_theme("light"))
        
        language_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label="Language", menu=language_menu)
        
        languages = ["Python", "JavaScript", "Java", "C++", "C", "Go", "Rust", "PHP", "Ruby"]
        for lang in languages:
            language_menu.add_command(label=lang, command=lambda l=lang.lower(): self.app.set_language(l))
