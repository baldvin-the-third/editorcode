"""Code editor widget with line numbers and basic features"""

import customtkinter as ctk
import tkinter as tk
from tkinter import font

class LineNumbers(ctk.CTkCanvas):
    """Line numbers widget"""
    
    def __init__(self, master, text_widget, **kwargs):
        super().__init__(master, **kwargs)
        self.text_widget = text_widget
        self.configure(width=50, bg="#2b2b2b", highlightthickness=0)
    
    def redraw(self, *args):
        """Redraw line numbers"""
        self.delete("all")
        
        i = self.text_widget.index("@0,0")
        while True:
            dline = self.text_widget.dlineinfo(i)
            if dline is None:
                break
            y = dline[1]
            linenum = str(i).split(".")[0]
            self.create_text(5, y, anchor="nw", text=linenum, fill="#95A5A6", 
                           font=("Consolas", 10))
            i = self.text_widget.index(f"{i}+1line")

class CodeEditor(ctk.CTkTextbox):
    """Code editor widget with syntax highlighting and features"""
    
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        
        self.configure(
            wrap="none",
            font=("Consolas", 12),
            undo=True,
            maxundo=-1
        )
        
        self.suggestion_text = ""
        self.suggestion_start = None
        
        self.bind("<Tab>", self.handle_tab)
        self.bind("<KeyPress>", self.on_key_press)
        self.bind("<Escape>", self.reject_suggestion)
        
        self.configure_tags()
    
    def configure_tags(self):
        """Configure text tags for syntax highlighting"""
        textbox = self._textbox
        textbox.tag_configure("suggestion", foreground="#7F8C8D", font=("Consolas", 12, "italic"))
        textbox.tag_configure("keyword", foreground="#FF6B6B")
        textbox.tag_configure("string", foreground="#4ECDC4")
        textbox.tag_configure("comment", foreground="#95A5A6")
        textbox.tag_configure("function", foreground="#F7DC6F")
        textbox.tag_configure("number", foreground="#BB8FCE")
    
    def handle_tab(self, event):
        """Handle tab key - accept suggestion or insert spaces"""
        if self.suggestion_text:
            self.accept_suggestion()
            return "break"
        else:
            self.insert("insert", "    ")
            return "break"
    
    def on_key_press(self, event):
        """Handle key press events"""
        if event.keysym == "Escape":
            return
        
        if self.suggestion_text and event.char and event.char.isprintable():
            self.reject_suggestion()
    
    def show_suggestion(self, suggestion):
        """Show code completion suggestion"""
        if not suggestion:
            return
        
        self.suggestion_text = suggestion
        self.suggestion_start = self.index("insert")
        
        self.insert("insert", suggestion, "suggestion")
        self.mark_set("insert", self.suggestion_start)
    
    def accept_suggestion(self):
        """Accept the current suggestion"""
        if not self.suggestion_text:
            return
        
        self.tag_remove("suggestion", self.suggestion_start, f"{self.suggestion_start}+{len(self.suggestion_text)}c")
        self.mark_set("insert", f"{self.suggestion_start}+{len(self.suggestion_text)}c")
        
        self.suggestion_text = ""
        self.suggestion_start = None
    
    def reject_suggestion(self, event=None):
        """Reject the current suggestion"""
        if not self.suggestion_text or not self.suggestion_start:
            return
        
        self.delete(self.suggestion_start, f"{self.suggestion_start}+{len(self.suggestion_text)}c")
        self.suggestion_text = ""
        self.suggestion_start = None
    
    def get_current_line(self):
        """Get current line content before cursor"""
        line_start = self.index("insert linestart")
        line_end = self.index("insert")
        return self.get(line_start, line_end)
    
    def get_context(self, lines=20):
        """Get code context around cursor"""
        current_pos = self.index("insert")
        line_num = int(current_pos.split(".")[0])
        
        start_line = max(1, line_num - lines)
        start_pos = f"{start_line}.0"
        end_pos = current_pos
        
        return self.get(start_pos, end_pos)
    
    def apply_treesitter_highlighting(self, language="python"):
        """Apply tree-sitter based syntax highlighting"""
        try:
            from parser.highlighter import SyntaxHighlighter
            
            content = self.get("1.0", "end-1c")
            if not content.strip():
                return
            
            highlighter = SyntaxHighlighter(language)
            highlights = highlighter.get_highlights(content)
            
            for tag in ["keyword", "string", "comment", "function", "number"]:
                self._textbox.tag_remove(tag, "1.0", "end")
            
            for highlight in highlights:
                if "start" in highlight and "end" in highlight:
                    start_line = content[:highlight["start"]].count('\n') + 1
                    start_col = highlight["start"] - content[:highlight["start"]].rfind('\n') - 1
                    end_line = content[:highlight["end"]].count('\n') + 1
                    end_col = highlight["end"] - content[:highlight["end"]].rfind('\n') - 1
                    
                    start_pos = f"{start_line}.{start_col}"
                    end_pos = f"{end_line}.{end_col}"
                    
                    self._textbox.tag_add(highlight["tag"], start_pos, end_pos)
        except Exception as e:
            print(f"Tree-sitter highlighting error: {e}")
            self.apply_basic_highlighting()
    
    def apply_basic_highlighting(self):
        """Apply basic keyword highlighting (fallback)"""
        content = self.get("1.0", "end")
        
        keywords = ["def", "class", "if", "else", "elif", "for", "while", "return", 
                   "import", "from", "try", "except", "with", "as", "lambda", "yield",
                   "function", "var", "let", "const", "public", "private", "static"]
        
        for tag in ["keyword", "string", "comment"]:
            self._textbox.tag_remove(tag, "1.0", "end")
        
        for keyword in keywords:
            start = "1.0"
            while True:
                pos = self.search(f"\\m{keyword}\\M", start, "end", regexp=True)
                if not pos:
                    break
                end_pos = f"{pos}+{len(keyword)}c"
                self._textbox.tag_add("keyword", pos, end_pos)
                start = end_pos
