"""AI-Powered Code Editor - Main Application"""

import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import sys

from gui.editor import CodeEditor, LineNumbers
from gui.console import Console
from gui.menubar import MenuBar
from engine.executor import CodeExecutor
from engine.language_config import get_language_from_extension
from ml.completion import CodeCompletion
from utils.config import Config
from utils.debounce import Debouncer

class CodeEditorIDE(ctk.CTk):
    """Main IDE Application"""
    
    def __init__(self):
        super().__init__()
        
        self.title("AI Code Editor")
        self.geometry("1200x800")
        
        self.app_config = Config()
        self.executor = CodeExecutor(timeout=3)
        self.completion = CodeCompletion()
        self.debouncer = Debouncer(delay=5.0)
        
        self.current_file = None
        self.current_language = "python"
        self.is_modified = False
        
        ctk.set_appearance_mode(self.app_config.get("theme", "dark"))
        
        self.setup_ui()
        self.setup_bindings()
        
        from parser.highlighter import SyntaxHighlighter
        SyntaxHighlighter.initialize()
        
        print("AI Code Editor started!")
        print("Features:")
        print("- Multi-language support (Python, JavaScript, Java, C++, Go, Rust, etc.)")
        print("- Tree-sitter based syntax highlighting")
        print("- Code execution with F5 or Run menu")
        print("- AI code completion with 5-second delay (TAB to accept, ESC to reject)")
        print("- Multiple tab support available (gui/tabs.py)")
        print("")
        print("Try writing some code and press F5 to run it!")
    
    def setup_ui(self):
        """Setup the UI components"""
        self.menubar = MenuBar(self, self)
        
        toolbar_frame = ctk.CTkFrame(self, height=40)
        toolbar_frame.pack(fill="x", padx=5, pady=5)
        
        run_btn = ctk.CTkButton(toolbar_frame, text="▶ Run (F5)", command=self.run_code, width=100)
        run_btn.pack(side="left", padx=5)
        
        stop_btn = ctk.CTkButton(toolbar_frame, text="⏹ Stop", command=self.stop_execution, width=80)
        stop_btn.pack(side="left", padx=5)
        
        clear_btn = ctk.CTkButton(toolbar_frame, text="🗑 Clear", command=lambda: self.console.clear(), width=80)
        clear_btn.pack(side="left", padx=5)
        
        self.lang_var = tk.StringVar(value="Python")
        lang_dropdown = ctk.CTkOptionMenu(
            toolbar_frame,
            variable=self.lang_var,
            values=["Python", "JavaScript", "Java", "C++", "C", "Go", "Rust", "PHP", "Ruby"],
            command=self.on_language_change,
            width=120
        )
        lang_dropdown.pack(side="left", padx=5)
        
        main_container = ctk.CTkFrame(self)
        main_container.pack(fill="both", expand=True, padx=5, pady=5)
        
        editor_frame = ctk.CTkFrame(main_container)
        editor_frame.pack(fill="both", expand=True)
        
        line_frame = tk.Frame(editor_frame, bg="#2b2b2b")
        line_frame.pack(side="left", fill="y")
        
        self.editor = CodeEditor(editor_frame)
        self.editor.pack(side="left", fill="both", expand=True)
        
        self.line_numbers = LineNumbers(line_frame, self.editor)
        self.line_numbers.pack(fill="y")
        
        console_label = ctk.CTkLabel(main_container, text="Output Console", anchor="w")
        console_label.pack(fill="x", pady=(10, 5))
        
        self.console = Console(main_container)
        self.console.pack(fill="both", pady=(0, 5))
        
        status_frame = ctk.CTkFrame(self, height=25)
        status_frame.pack(fill="x", side="bottom")
        
        self.status_label = ctk.CTkLabel(status_frame, text="Ready", anchor="w")
        self.status_label.pack(side="left", padx=10)
        
        self.cursor_label = ctk.CTkLabel(status_frame, text="Ln 1, Col 1", anchor="e")
        self.cursor_label.pack(side="right", padx=10)
    
    def setup_bindings(self):
        """Setup keyboard bindings"""
        self.bind("<Control-n>", lambda e: self.new_file())
        self.bind("<Control-o>", lambda e: self.open_file())
        self.bind("<Control-s>", lambda e: self.save_file())
        self.bind("<Control-Shift-S>", lambda e: self.save_file_as())
        self.bind("<F5>", lambda e: self.run_code())
        
        self.editor.bind("<KeyRelease>", self.on_text_change)
        self.editor.bind("<Button-1>", self.update_cursor_position)
        self.editor.bind("<KeyRelease>", self.update_cursor_position, add="+")
        
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def on_text_change(self, event=None):
        """Handle text changes"""
        self.is_modified = True
        self.update_title()
        
        self.line_numbers.redraw()
        
        self.debouncer.debounce(self.trigger_completion)
    
    def trigger_completion(self):
        """Trigger code completion after debounce delay"""
        current_line = self.editor.get_current_line()
        context = self.editor.get_context()
        
        self.completion.generate_completion(
            context,
            current_line,
            self.current_language,
            callback=lambda suggestion: self.after(0, lambda: self.editor.show_suggestion(suggestion))
        )
    
    def update_cursor_position(self, event=None):
        """Update cursor position in status bar"""
        pos = self.editor.index("insert")
        line, col = pos.split(".")
        self.cursor_label.configure(text=f"Ln {line}, Col {int(col)+1}")
    
    def new_file(self):
        """Create new file"""
        if self.is_modified:
            if not self.ask_save_changes():
                return
        
        self.editor.delete("1.0", "end")
        self.current_file = None
        self.is_modified = False
        self.update_title()
    
    def open_file(self):
        """Open file"""
        if self.is_modified:
            if not self.ask_save_changes():
                return
        
        filepath = filedialog.askopenfilename(
            title="Open File",
            filetypes=[
                ("All Files", "*.*"),
                ("Python", "*.py"),
                ("JavaScript", "*.js"),
                ("Java", "*.java"),
                ("C++", "*.cpp"),
                ("C", "*.c")
            ]
        )
        
        if filepath:
            try:
                with open(filepath, 'r') as f:
                    content = f.read()
                
                self.editor.delete("1.0", "end")
                self.editor.insert("1.0", content)
                
                self.current_file = filepath
                self.is_modified = False
                
                lang = get_language_from_extension(filepath)
                self.set_language(lang)
                
                self.app_config.add_recent_file(filepath)
                self.update_title()
                
                self.editor.apply_treesitter_highlighting(self.current_language)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file: {e}")
    
    def save_file(self):
        """Save file"""
        if self.current_file:
            try:
                content = self.editor.get("1.0", "end-1c")
                with open(self.current_file, 'w') as f:
                    f.write(content)
                self.is_modified = False
                self.update_title()
                self.status_label.configure(text=f"Saved: {self.current_file}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {e}")
        else:
            self.save_file_as()
    
    def save_file_as(self):
        """Save file as"""
        filepath = filedialog.asksaveasfilename(
            title="Save As",
            defaultextension=".py",
            filetypes=[
                ("Python", "*.py"),
                ("JavaScript", "*.js"),
                ("Java", "*.java"),
                ("C++", "*.cpp"),
                ("All Files", "*.*")
            ]
        )
        
        if filepath:
            self.current_file = filepath
            self.save_file()
    
    def run_code(self):
        """Run the current code"""
        code = self.editor.get("1.0", "end-1c")
        
        if not code.strip():
            self.console.write("No code to execute.\n", "warning")
            return
        
        self.console.clear()
        self.console.write(f"Running {self.current_language} code...\n", "success")
        self.status_label.configure(text="Executing...")
        
        def on_complete(result):
            self.after(0, lambda: self.display_result(result))
        
        self.executor.execute(code, self.current_language, callback=on_complete)
    
    def display_result(self, result):
        """Display execution result"""
        if result["success"]:
            self.console.write_output(result["output"], success=True)
            self.status_label.configure(text="Execution completed successfully")
        else:
            self.console.write_output(result["output"], success=False)
            self.status_label.configure(text="Execution failed")
    
    def stop_execution(self):
        """Stop code execution"""
        if self.executor.stop():
            self.console.write("Execution stopped.\n", "warning")
            self.status_label.configure(text="Stopped")
    
    def set_language(self, language):
        """Set current language"""
        self.current_language = language.lower()
        self.lang_var.set(language.capitalize())
        self.status_label.configure(text=f"Language: {language.capitalize()}")
        self.editor.apply_treesitter_highlighting(self.current_language)
    
    def on_language_change(self, choice):
        """Handle language dropdown change"""
        self.set_language(choice.lower())
    
    def set_theme(self, theme):
        """Set application theme"""
        ctk.set_appearance_mode(theme)
        self.app_config.set("theme", theme)
    
    def update_title(self):
        """Update window title"""
        title = "AI Code Editor"
        if self.current_file:
            title += f" - {self.current_file}"
        if self.is_modified:
            title += " *"
        self.title(title)
    
    def ask_save_changes(self):
        """Ask user to save changes"""
        result = messagebox.askyesnocancel(
            "Save Changes",
            "Do you want to save changes?"
        )
        
        if result is None:
            return False
        elif result:
            self.save_file()
        return True
    
    def on_closing(self):
        """Handle window close event"""
        if self.is_modified:
            if not self.ask_save_changes():
                return
        
        self.app_config.set("window_geometry", self.geometry())
        self.quit()

def main():
    """Main entry point"""
    app = CodeEditorIDE()
    app.mainloop()

if __name__ == "__main__":
    main()
