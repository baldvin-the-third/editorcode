"""Code execution engine for multiple languages"""

import subprocess
import tempfile
import os
import threading
from engine.language_config import get_language_config

class CodeExecutor:
    """Execute code in multiple languages"""
    
    def __init__(self, timeout=3):
        self.timeout = timeout
        self.current_process = None
        self.is_running = False
    
    def execute(self, code, language, callback=None):
        """Execute code and return output"""
        if self.is_running:
            return {"success": False, "output": "Code is already running. Stop it first."}
        
        self.is_running = True
        thread = threading.Thread(target=self._run_code, args=(code, language, callback))
        thread.daemon = True
        thread.start()
    
    def _run_code(self, code, language, callback=None):
        """Run code in background thread"""
        result = self._execute_sync(code, language)
        self.is_running = False
        if callback:
            callback(result)
    
    def _execute_sync(self, code, language):
        """Synchronously execute code"""
        lang_config = get_language_config(language)
        
        try:
            if language == "python":
                return self._execute_python(code)
            elif language == "javascript":
                return self._execute_javascript(code)
            elif language == "java":
                return self._execute_java(code)
            elif language in ["cpp", "c"]:
                return self._execute_c_cpp(code, language)
            elif language == "go":
                return self._execute_go(code)
            elif language == "rust":
                return self._execute_rust(code)
            elif language == "php":
                return self._execute_php(code)
            elif language == "ruby":
                return self._execute_ruby(code)
            else:
                return {"success": False, "output": f"Language '{language}' not supported for execution"}
        except subprocess.TimeoutExpired:
            return {"success": False, "output": f"Execution timed out after {self.timeout} seconds"}
        except Exception as e:
            return {"success": False, "output": f"Execution error: {str(e)}"}
    
    def _execute_python(self, code):
        """Execute Python code"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            result = subprocess.run(
                ['python3', temp_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            output = result.stdout + result.stderr
            return {"success": result.returncode == 0, "output": output, "returncode": result.returncode}
        finally:
            os.unlink(temp_file)
    
    def _execute_javascript(self, code):
        """Execute JavaScript code"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            result = subprocess.run(
                ['node', temp_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            output = result.stdout + result.stderr
            return {"success": result.returncode == 0, "output": output, "returncode": result.returncode}
        except FileNotFoundError:
            return {"success": False, "output": "Node.js not found. Please install Node.js to run JavaScript code."}
        finally:
            os.unlink(temp_file)
    
    def _execute_java(self, code):
        """Execute Java code"""
        import re
        match = re.search(r'public\s+class\s+(\w+)', code)
        if not match:
            return {"success": False, "output": "No public class found in Java code"}
        
        class_name = match.group(1)
        temp_dir = tempfile.mkdtemp()
        java_file = os.path.join(temp_dir, f"{class_name}.java")
        
        try:
            with open(java_file, 'w') as f:
                f.write(code)
            
            compile_result = subprocess.run(
                ['javac', java_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            if compile_result.returncode != 0:
                return {"success": False, "output": f"Compilation error:\n{compile_result.stderr}"}
            
            run_result = subprocess.run(
                ['java', '-cp', temp_dir, class_name],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            output = run_result.stdout + run_result.stderr
            return {"success": run_result.returncode == 0, "output": output, "returncode": run_result.returncode}
        
        except FileNotFoundError:
            return {"success": False, "output": "Java compiler not found. Please install JDK to run Java code."}
        finally:
            import shutil
            shutil.rmtree(temp_dir)
    
    def _execute_c_cpp(self, code, language):
        """Execute C/C++ code"""
        suffix = '.cpp' if language == 'cpp' else '.c'
        compiler = 'g++' if language == 'cpp' else 'gcc'
        
        temp_dir = tempfile.mkdtemp()
        source_file = os.path.join(temp_dir, f"main{suffix}")
        executable = os.path.join(temp_dir, "a.out")
        
        try:
            with open(source_file, 'w') as f:
                f.write(code)
            
            compile_result = subprocess.run(
                [compiler, source_file, '-o', executable],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            if compile_result.returncode != 0:
                return {"success": False, "output": f"Compilation error:\n{compile_result.stderr}"}
            
            run_result = subprocess.run(
                [executable],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            output = run_result.stdout + run_result.stderr
            return {"success": run_result.returncode == 0, "output": output, "returncode": run_result.returncode}
        
        except FileNotFoundError:
            return {"success": False, "output": f"{compiler} not found. Please install GCC to run {language.upper()} code."}
        finally:
            import shutil
            shutil.rmtree(temp_dir)
    
    def _execute_go(self, code):
        """Execute Go code"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.go', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            result = subprocess.run(
                ['go', 'run', temp_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            output = result.stdout + result.stderr
            return {"success": result.returncode == 0, "output": output, "returncode": result.returncode}
        except FileNotFoundError:
            return {"success": False, "output": "Go not found. Please install Go to run Go code."}
        finally:
            os.unlink(temp_file)
    
    def _execute_rust(self, code):
        """Execute Rust code"""
        temp_dir = tempfile.mkdtemp()
        source_file = os.path.join(temp_dir, "main.rs")
        executable = os.path.join(temp_dir, "main")
        
        try:
            with open(source_file, 'w') as f:
                f.write(code)
            
            compile_result = subprocess.run(
                ['rustc', source_file, '-o', executable],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            if compile_result.returncode != 0:
                return {"success": False, "output": f"Compilation error:\n{compile_result.stderr}"}
            
            run_result = subprocess.run(
                [executable],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            output = run_result.stdout + run_result.stderr
            return {"success": run_result.returncode == 0, "output": output, "returncode": run_result.returncode}
        
        except FileNotFoundError:
            return {"success": False, "output": "Rust compiler not found. Please install Rust to run Rust code."}
        finally:
            import shutil
            shutil.rmtree(temp_dir)
    
    def _execute_php(self, code):
        """Execute PHP code"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.php', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            result = subprocess.run(
                ['php', temp_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            output = result.stdout + result.stderr
            return {"success": result.returncode == 0, "output": output, "returncode": result.returncode}
        except FileNotFoundError:
            return {"success": False, "output": "PHP not found. Please install PHP to run PHP code."}
        finally:
            os.unlink(temp_file)
    
    def _execute_ruby(self, code):
        """Execute Ruby code"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.rb', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            result = subprocess.run(
                ['ruby', temp_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            output = result.stdout + result.stderr
            return {"success": result.returncode == 0, "output": output, "returncode": result.returncode}
        except FileNotFoundError:
            return {"success": False, "output": "Ruby not found. Please install Ruby to run Ruby code."}
        finally:
            os.unlink(temp_file)
    
    def stop(self):
        """Stop current execution"""
        if self.current_process:
            try:
                self.current_process.kill()
                self.is_running = False
                return True
            except:
                pass
        return False
