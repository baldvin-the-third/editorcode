# AI-Powered Code Editor IDE

## Project Overview

A fully-featured desktop IDE application built with Python and CustomTkinter, featuring intelligent code completion, multi-language support, syntax highlighting, and integrated code execution.

## Current State

The IDE is successfully implemented and running with the following features:
- ✅ CustomTkinter-based GUI with modern dark/light themes
- ✅ Multi-language support (Python, JavaScript, Java, C++, C, Go, Rust, PHP, Ruby)
- ✅ **Tree-sitter based syntax highlighting** (Python, JavaScript, Java, C++, Go, Rust) - fully functional
- ✅ Code execution engine with subprocess isolation and 3-second timeout
- ✅ Output console with color-coded success/error messages
- ✅ Rule-based code completion with 5-second debounce trigger
- ✅ TAB/ESC keyboard interactions for accepting/rejecting suggestions
- ✅ File management (open, save, save as, recent files)
- ✅ Persistent configuration management
- ✅ Line numbers and cursor position tracking
- ✅ Menu bar with File, Edit, Run, and Settings menus
- ✅ Keyboard shortcuts (Ctrl+N, Ctrl+O, Ctrl+S, F5, etc.)
- ✅ TabManager class for multiple file tabs (available for integration)

## Architecture

### Project Structure
```
/workspace/
├── main.py                 # Application entry point
├── gui/                    # GUI components
│   ├── editor.py          # Code editor widget with line numbers
│   ├── console.py         # Output console for execution results
│   └── menubar.py         # Menu bar and toolbar
├── engine/                # Code execution
│   ├── executor.py        # Multi-language code execution
│   └── language_config.py # Language definitions and configs
├── ml/                    # Code completion
│   ├── completion.py      # Completion engine
│   └── context_extractor.py # Context extraction
└── utils/                 # Utilities
    ├── config.py          # Configuration management
    └── debounce.py        # Debounce helper for delayed actions
```

### Key Components

1. **CodeEditorIDE (main.py)**: Main application window managing all components
2. **CodeEditor (gui/editor.py)**: CTkTextbox-based editor with syntax highlighting
3. **Console (gui/console.py)**: Output display for code execution results
4. **CodeExecutor (engine/executor.py)**: Handles multi-language code execution
5. **CodeCompletion (ml/completion.py)**: Provides code suggestions
6. **Config (utils/config.py)**: Persistent settings management

## Recent Changes

### October 23, 2025
- Implemented complete IDE structure with organized modules
- Created GUI with CustomTkinter (menu bar, toolbar, editor, console, status bar)
- Built multi-language execution engine supporting 9+ languages
- **Integrated tree-sitter syntax highlighting** with proper Language and Parser API usage
- Installed tree-sitter language parsers (python, javascript, java, cpp, go, rust)
- Created SyntaxHighlighter class with tree traversal and token tagging
- Added `apply_treesitter_highlighting()` method to CodeEditor with fallback to basic highlighting
- Implemented TabManager class for multiple file editing support
- Added rule-based code completion with 5-second debounce trigger
- Implemented file operations (new, open, save, save as)
- Fixed naming collision between Config object and tk.config() method
- Resolved CTkTextbox tag configuration by accessing internal _textbox widget
- Fixed Parser initialization to use correct tree-sitter 0.25.x API: `Parser(Language(...))`
- Successfully launched application in Replit environment with all parsers initialized

## Technical Decisions

### GUI Framework: CustomTkinter
- Modern appearance with built-in dark/light theme support
- Cross-platform compatibility
- Easy-to-use API similar to tkinter

### Code Execution: Subprocess Isolation
- Each language executed in separate subprocess for safety
- 3-second timeout prevents infinite loops
- Proper error handling and output capture

### Code Completion: Rule-Based (Current)
- ML models disabled due to Replit memory constraints
- Lightweight rule-based suggestions for common patterns
- 5-second inactivity trigger prevents excessive calls
- Graceful UI with ghost text and keyboard interactions

### Configuration: JSON-Based
- Persistent settings stored in config.json
- Includes theme, font, tab size, recent files, window geometry
- Auto-save on changes

## Known Limitations

1. **GUI Display**: Desktop GUIs have limited support in Replit web environment
2. **ML Models**: Large transformer models (Code Llama, DeepSeek) not loaded due to memory constraints - using rule-based completion instead
3. **Multiple Tabs**: TabManager infrastructure exists but not integrated into UI - single file editing only
4. **Tree-sitter Coverage**: Only 6 languages have tree-sitter parsers (Python, JS, Java, C++, Go, Rust) - others use fallback highlighting  
5. **Debugging**: Advanced debugging features (breakpoints, step-through) not yet implemented
6. **Code Folding**: Not implemented yet

## Future Enhancements

### Planned Features
- [ ] Tree-sitter based syntax highlighting for accurate token parsing
- [ ] Debugging with breakpoints and step-through execution
- [ ] Variable inspection panel during debugging
- [ ] Code folding for functions and classes
- [ ] Multiple file tabs
- [ ] Find and replace functionality
- [ ] Git integration
- [ ] Project-wide search
- [ ] Auto-indentation improvements
- [ ] Bracket auto-completion

### ML Integration (Future)
When memory resources allow:
- Local transformer model integration (Ollama or Hugging Face)
- Context-aware code completion
- Multi-line suggestions
- Code generation from comments

## User Preferences

No specific user preferences recorded yet.

## Dependencies

- **customtkinter** (5.2.2): Modern UI framework
- **tree-sitter** (0.25.2): Code parsing (ready for future syntax highlighting)
- **darkdetect** (0.8.0): System theme detection
- **packaging** (25.0): Version management

## How to Use

1. **Run the IDE**: `python main.py`
2. **Write Code**: Type in the editor panel
3. **Select Language**: Use dropdown in toolbar
4. **Run Code**: Press F5 or click Run button
5. **View Output**: Check console panel below editor
6. **Save Work**: Ctrl+S to save file

## Notes

- Application runs successfully with basic GUI display in Replit
- Code execution works for Python (tested), other languages require their respective compilers
- Theme switching works correctly between dark and light modes
- Configuration persists across sessions
- Auto-completion triggers correctly after 5 seconds of typing inactivity
