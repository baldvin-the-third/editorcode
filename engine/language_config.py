"""Language configuration for syntax highlighting and execution"""

LANGUAGES = {
    "python": {
        "name": "Python",
        "extensions": [".py", ".pyw"],
        "comment": "#",
        "execute_cmd": ["python3"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "javascript": {
        "name": "JavaScript",
        "extensions": [".js", ".mjs"],
        "comment": "//",
        "execute_cmd": ["node"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "java": {
        "name": "Java",
        "extensions": [".java"],
        "comment": "//",
        "compile_cmd": ["javac"],
        "execute_cmd": ["java"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "cpp": {
        "name": "C++",
        "extensions": [".cpp", ".cc", ".cxx", ".hpp", ".h"],
        "comment": "//",
        "compile_cmd": ["g++", "-o"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "c": {
        "name": "C",
        "extensions": [".c", ".h"],
        "comment": "//",
        "compile_cmd": ["gcc", "-o"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "go": {
        "name": "Go",
        "extensions": [".go"],
        "comment": "//",
        "execute_cmd": ["go", "run"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "rust": {
        "name": "Rust",
        "extensions": [".rs"],
        "comment": "//",
        "compile_cmd": ["rustc"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "php": {
        "name": "PHP",
        "extensions": [".php"],
        "comment": "//",
        "execute_cmd": ["php"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "ruby": {
        "name": "Ruby",
        "extensions": [".rb"],
        "comment": "#",
        "execute_cmd": ["ruby"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    },
    "typescript": {
        "name": "TypeScript",
        "extensions": [".ts", ".tsx"],
        "comment": "//",
        "execute_cmd": ["ts-node"],
        "color_scheme": {
            "keyword": "#FF6B6B",
            "string": "#4ECDC4",
            "comment": "#95A5A6",
            "function": "#F7DC6F",
            "number": "#BB8FCE",
            "operator": "#E74C3C",
            "variable": "#ECF0F1"
        }
    }
}

def get_language_from_extension(filename):
    """Detect language from file extension"""
    if not filename:
        return "python"
    
    for lang_id, lang_config in LANGUAGES.items():
        for ext in lang_config["extensions"]:
            if filename.endswith(ext):
                return lang_id
    return "python"

def get_language_config(language_id):
    """Get language configuration"""
    return LANGUAGES.get(language_id, LANGUAGES["python"])
