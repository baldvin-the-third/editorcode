"""Extract code context for ML model"""

class ContextExtractor:
    """Extract meaningful code context for completion"""
    
    def __init__(self):
        pass
    
    def extract_context(self, code, cursor_position, language):
        """Extract code context around cursor"""
        lines = code.split('\n')
        
        context = {
            "previous_lines": lines[-20:] if len(lines) > 20 else lines,
            "current_line": lines[-1] if lines else "",
            "language": language,
            "indent_level": self._get_indent_level(lines[-1] if lines else "")
        }
        
        return context
    
    def _get_indent_level(self, line):
        """Get indentation level of line"""
        return len(line) - len(line.lstrip())
