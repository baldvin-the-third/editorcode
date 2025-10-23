"""Output console widget for displaying execution results"""

import customtkinter as ctk

class Console(ctk.CTkTextbox):
    """Console widget for output display"""
    
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(state="disabled", wrap="word", height=200)
        
        self.tag_config("error", foreground="#FF6B6B")
        self.tag_config("success", foreground="#4ECDC4")
        self.tag_config("warning", foreground="#F7DC6F")
    
    def write(self, text, tag=None):
        """Write text to console"""
        self.configure(state="normal")
        if tag:
            self.insert("end", text, tag)
        else:
            self.insert("end", text)
        self.see("end")
        self.configure(state="disabled")
    
    def write_output(self, output, success=True):
        """Write execution output"""
        tag = "success" if success else "error"
        self.write(output + "\n", tag)
    
    def clear(self):
        """Clear console"""
        self.configure(state="normal")
        self.delete("1.0", "end")
        self.configure(state="disabled")
