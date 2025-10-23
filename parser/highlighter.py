"""Tree-sitter based syntax highlighter"""

from tree_sitter import Language, Parser, Query
import tree_sitter_python as tspython
import tree_sitter_javascript as tsjavascript
import tree_sitter_java as tsjava
import tree_sitter_cpp as tscpp
import tree_sitter_go as tsgo
import tree_sitter_rust as tsrust

class SyntaxHighlighter:
    """Syntax highlighter using tree-sitter"""
    
    LANGUAGES = {
        "python": None,
        "javascript": None,
        "java": None,
        "cpp": None,
        "c": None,
        "go": None,
        "rust": None
    }
    
    PARSERS = {}
    
    @classmethod
    def initialize(cls):
        """Initialize all language parsers"""
        try:
            cls.LANGUAGES["python"] = Language(tspython.language())
            cls.LANGUAGES["javascript"] = Language(tsjavascript.language())
            cls.LANGUAGES["java"] = Language(tsjava.language())
            cls.LANGUAGES["cpp"] = Language(tscpp.language())
            cls.LANGUAGES["c"] = Language(tscpp.language())
            cls.LANGUAGES["go"] = Language(tsgo.language())
            cls.LANGUAGES["rust"] = Language(tsrust.language())
            
            for lang_id, language in cls.LANGUAGES.items():
                if language:
                    cls.PARSERS[lang_id] = Parser(language)
            
            print(f"Tree-sitter initialized successfully for {len(cls.PARSERS)} languages")
        except Exception as e:
            print(f"Error initializing tree-sitter languages: {e}")
            import traceback
            traceback.print_exc()
    
    def __init__(self, language="python"):
        if not self.PARSERS:
            self.initialize()
        
        lang_map = {
            "c++": "cpp",
            "c#": "c_sharp",
            "typescript": "javascript"
        }
        
        normalized_lang = lang_map.get(language.lower(), language.lower())
        self.language = normalized_lang
        self.parser = self.PARSERS.get(normalized_lang)
        self.tree = None
    
    def parse(self, code):
        """Parse code and return syntax tree"""
        if not self.parser:
            return None
        
        try:
            code_bytes = code.encode('utf8')
            self.tree = self.parser.parse(code_bytes)
            return self.tree
        except Exception as e:
            print(f"Parse error: {e}")
            return None
    
    def get_highlights(self, code):
        """Get syntax highlighting tags for code"""
        tree = self.parse(code)
        if not tree:
            return []
        
        highlights = []
        
        try:
            self._traverse_tree(tree.root_node, highlights, code.encode('utf8'))
        except Exception as e:
            print(f"Highlight error: {e}")
        
        return highlights
    
    def _traverse_tree(self, node, highlights, code_bytes):
        """Traverse syntax tree and extract highlighting info"""
        node_type = node.type
        
        tag = self._get_tag_for_node_type(node_type)
        
        if tag and node.start_byte < node.end_byte:
            start_pos = self._byte_to_char_pos(code_bytes, node.start_byte)
            end_pos = self._byte_to_char_pos(code_bytes, node.end_byte)
            highlights.append({
                "start": start_pos,
                "end": end_pos,
                "tag": tag,
                "text": code_bytes[node.start_byte:node.end_byte].decode('utf8', errors='ignore')
            })
        
        for child in node.children:
            self._traverse_tree(child, highlights, code_bytes)
    
    def _get_tag_for_node_type(self, node_type):
        """Map node type to highlighting tag"""
        keyword_types = {
            "if", "else", "elif", "for", "while", "def", "class", 
            "return", "import", "from", "try", "except", "with",
            "function", "const", "let", "var", "public", "private",
            "static", "void", "int", "float", "double", "boolean",
            "if_statement", "for_statement", "while_statement",
            "function_definition", "class_definition"
        }
        
        string_types = {
            "string", "string_literal", "string_content",
            "character_literal", "raw_string_literal"
        }
        
        comment_types = {
            "comment", "line_comment", "block_comment"
        }
        
        function_types = {
            "function_declaration", "function_definition",
            "method_declaration", "method_definition",
            "call_expression", "function_item"
        }
        
        number_types = {
            "integer", "float", "number", "integer_literal",
            "float_literal", "decimal_integer_literal"
        }
        
        if node_type in keyword_types or "keyword" in node_type:
            return "keyword"
        elif node_type in string_types:
            return "string"
        elif node_type in comment_types:
            return "comment"
        elif node_type in function_types:
            return "function"
        elif node_type in number_types:
            return "number"
        
        return None
    
    def _byte_to_char_pos(self, code_bytes, byte_pos):
        """Convert byte position to character position"""
        try:
            char_pos = len(code_bytes[:byte_pos].decode('utf8', errors='ignore'))
            return char_pos
        except:
            return byte_pos
    
    def set_language(self, language):
        """Change the highlighting language"""
        self.language = language
        self.parser = self.PARSERS.get(language)
