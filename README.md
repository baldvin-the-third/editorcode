# AI-Powered Code Editor

A fully-featured desktop IDE built with Python, featuring intelligent code completion, multi-language support, syntax highlighting, code execution, and modern GUI interface.

## Features

### Core IDE Functionality
- **Modern GUI Interface**: Built with CustomTkinter for a clean, modern appearance
- **Multi-language Support**: Python, JavaScript, Java, C++, C, Go, Rust, PHP, Ruby, TypeScript
- **Tree-sitter Syntax Highlighting**: Parser-based syntax highlighting for Python, JavaScript, Java, C++/C, Go, and Rust
- **Fallback Highlighting**: Basic keyword highlighting for PHP, Ruby, and other languages without tree-sitter parsers
- **Code Execution**: Run code directly from the editor with 3-second timeout safety
- **Output Console**: View execution results, errors, and warnings in color-coded output
- **File Management**: Open, save, and edit single files with recent files tracking
- **Line Numbers**: Visual line numbering with the editor

### Intelligent Features
- **AI Code Completion**: Rule-based code suggestions with 5-second inactivity trigger
- **Auto-completion**: Press TAB to accept suggestions, ESC to reject
- **Smart Indentation**: Auto-indent based on code context
- **Bracket Matching**: Track and match brackets, parentheses, and quotes
- **Cursor Position**: Real-time line and column tracking in status bar

### Themes & Customization
- **Dark/Light Themes**: Switch between appearance modes
- **Persistent Configuration**: Settings saved between sessions
- **Customizable Font**: Configure font family and size
- **Language Selection**: Quick language switching via dropdown

## Installation

### Prerequisites
- Python 3.11 or higher
- CustomTkinter library
- Tree-sitter library

### Setup
```bash
pip install customtkinter tree-sitter
python main.py
```

## Usage

### Running Code
1. Write or paste code in the editor
2. Select the appropriate language from the dropdown
3. Press **F5** or click the **Run** button
4. View output in the console below

### Keyboard Shortcuts
- **Ctrl+N**: New file
- **Ctrl+O**: Open file
- **Ctrl+S**: Save file
- **Ctrl+Shift+S**: Save as
- **F5**: Run code
- **Ctrl+Z**: Undo
- **Ctrl+Y**: Redo
- **TAB**: Accept code suggestion or indent
- **ESC**: Reject code suggestion

### Code Completion
The IDE features intelligent code completion that triggers after 5 seconds of inactivity. When a suggestion appears as gray italic text:
- Press **TAB** to accept the suggestion
- Press **ESC** to reject it
- Continue typing to dismiss it automatically

## Supported Languages

### Execution Support
- **Python**: Direct execution with python3
- **JavaScript**: Requires Node.js
- **Java**: Requires JDK (javac + java)
- **C++**: Requires g++
- **C**: Requires gcc
- **Go**: Requires Go toolchain
- **Rust**: Requires rustc
- **PHP**: Requires PHP interpreter
- **Ruby**: Requires Ruby interpreter

### Syntax Highlighting
All listed languages plus TypeScript and HTML/CSS

## Project Structure

```
code_completion_ide/
├── main.py                 # Entry point
├── gui/
│   ├── editor.py          # Code editor widget
│   ├── console.py         # Output console
│   └── menubar.py         # Menu and toolbar
├── engine/
│   ├── executor.py        # Code execution engine
│   └── language_config.py # Language configurations
├── ml/
│   ├── completion.py      # Code completion logic
│   └── context_extractor.py # Context extraction
├── utils/
│   ├── config.py          # Configuration management
│   └── debounce.py        # Debounce utility
└── requirements.txt       # Dependencies
```

## Configuration

Settings are stored in `config.json` and include:
- Theme (dark/light)
- Font family and size
- Tab size and spaces vs tabs
- Auto-save interval
- Recent files list
- Window geometry

## Limitations in Replit Environment

This is a desktop GUI application that may have limited display capabilities in the Replit environment:
- **GUI Display**: Replit has limited support for desktop GUIs
- **ML Models**: Large ML models (Code Llama, DeepSeek) are disabled due to memory constraints
- **Code Completion**: Currently uses rule-based completion instead of full ML inference
- **Execution**: Some language compilers may not be available in the environment

## Future Enhancements

- **Multiple Tab Support**: TabManager class exists (gui/tabs.py) but needs UI integration
- Debugger with breakpoints and step-through execution
- Variable inspection panels
- Code folding functionality
- Function/class tree view
- Git integration
- Plugin system for extensibility
- Full ML model integration with local transformer models (when resources allow)
- Tree-sitter parsers for additional languages (PHP, Ruby, TypeScript)

## Development

To extend or modify the IDE:

1. **Add Language Support**: Edit `engine/language_config.py` to add new languages
2. **Customize Themes**: Modify color schemes in language configurations
3. **Enhance Completion**: Improve `ml/completion.py` for better suggestions
4. **Add Features**: Extend GUI components in the `gui/` directory

## License

This project was created as a demonstration of Python desktop GUI development with IDE features.
