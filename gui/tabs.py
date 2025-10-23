"""Multiple tab support for code editor"""

import customtkinter as ctk
from tkinter import ttk
import tkinter as tk

class EditorTab:
    """Represents a single editor tab"""
    
    def __init__(self, tab_id, filename=None, content=""):
        self.tab_id = tab_id
        self.filename = filename
        self.content = content
        self.is_modified = False
        self.language = "python"
    
    def get_display_name(self):
        """Get display name for tab"""
        name = self.filename if self.filename else f"Untitled-{self.tab_id}"
        if self.is_modified:
            name += " *"
        return name

class TabManager:
    """Manages multiple editor tabs"""
    
    def __init__(self, parent, on_tab_change=None):
        self.parent = parent
        self.on_tab_change = on_tab_change
        self.tabs = {}
        self.active_tab_id = None
        self.next_tab_id = 1
        
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill="both", expand=True)
        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_selected)
        
        self.tab_widgets = {}
    
    def create_tab(self, filename=None, content=""):
        """Create a new tab"""
        tab_id = self.next_tab_id
        self.next_tab_id += 1
        
        tab = EditorTab(tab_id, filename, content)
        self.tabs[tab_id] = tab
        
        tab_frame = ctk.CTkFrame(self.notebook)
        self.tab_widgets[tab_id] = tab_frame
        
        self.notebook.add(tab_frame, text=tab.get_display_name())
        self.notebook.select(tab_frame)
        
        self.active_tab_id = tab_id
        
        if self.on_tab_change:
            self.on_tab_change(tab_id)
        
        return tab_id, tab_frame
    
    def close_tab(self, tab_id):
        """Close a tab"""
        if tab_id in self.tabs:
            tab_frame = self.tab_widgets[tab_id]
            self.notebook.forget(tab_frame)
            del self.tabs[tab_id]
            del self.tab_widgets[tab_id]
            
            if self.active_tab_id == tab_id:
                if self.tabs:
                    self.active_tab_id = list(self.tabs.keys())[0]
                else:
                    self.active_tab_id = None
    
    def get_active_tab(self):
        """Get active tab"""
        return self.tabs.get(self.active_tab_id)
    
    def update_tab_title(self, tab_id):
        """Update tab title"""
        if tab_id in self.tabs:
            tab = self.tabs[tab_id]
            tab_frame = self.tab_widgets[tab_id]
            tab_index = self.notebook.index(tab_frame)
            self.notebook.tab(tab_index, text=tab.get_display_name())
    
    def _on_tab_selected(self, event):
        """Handle tab selection"""
        try:
            current_tab_frame = self.notebook.select()
            for tab_id, frame in self.tab_widgets.items():
                if str(frame) == current_tab_frame:
                    self.active_tab_id = tab_id
                    if self.on_tab_change:
                        self.on_tab_change(tab_id)
                    break
        except:
            pass
