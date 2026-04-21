"""Error Collector Module - Captures errors from various compilers"""

import subprocess
import re
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional, Tuple
import os


@dataclass
class CompilerDiagnostic:
    """Structured compiler diagnostic"""
    error_type: str
    message: str
    file: str
    line: int
    column: int
    code_text: Optional[str] = None
    fix_hint: Optional[str] = None
    is_error: bool = True  # False for warnings


class CompilerErrorCollector:
    """Collects errors from different compilers"""
    
    def __init__(self):
        self.diagnostics: List[CompilerDiagnostic] = []
    
    def compile_c_with_gcc(self, source_file: str, output_file: str = "a.out") -> List[CompilerDiagnostic]:
        """
        Compile C file with GCC and capture errors
        
        Args:
            source_file: Path to C source file
            output_file: Output executable name
        
        Returns:
            List of CompilerDiagnostic objects
        """
        diagnostics = []
        
        try:
            # Run GCC with verbose error output
            result = subprocess.run(
                ['gcc', source_file, '-o', output_file, '-Wall', '-Wextra'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            # Parse errors
            errors = self._parse_gcc_output(result.stderr)
            diagnostics.extend(errors)
            
        except subprocess.TimeoutExpired:
            print(f"GCC compilation timed out for {source_file}")
        except FileNotFoundError:
            print("GCC not found. Make sure it's installed and in PATH.")
        
        return diagnostics
    
    def compile_c_with_clang(self, source_file: str, output_file: str = "a.out") -> List[CompilerDiagnostic]:
        """
        Compile C file with Clang and capture errors
        
        Args:
            source_file: Path to C source file
            output_file: Output executable name
        
        Returns:
            List of CompilerDiagnostic objects
        """
        diagnostics = []
        
        try:
            result = subprocess.run(
                ['clang', source_file, '-o', output_file, '-Wall', '-Wextra'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            # Parse errors
            errors = self._parse_clang_output(result.stderr)
            diagnostics.extend(errors)
            
        except subprocess.TimeoutExpired:
            print(f"Clang compilation timed out for {source_file}")
        except FileNotFoundError:
            print("Clang not found. Make sure it's installed and in PATH.")
        
        return diagnostics
    
    def run_python(self, source_file: str) -> List[CompilerDiagnostic]:
        """
        Run Python file and capture runtime errors
        
        Args:
            source_file: Path to Python file
        
        Returns:
            List of CompilerDiagnostic objects
        """
        diagnostics = []
        
        try:
            result = subprocess.run(
                ['python', source_file],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            # Parse errors from stderr
            if result.returncode != 0:
                errors = self._parse_python_output(result.stderr)
                diagnostics.extend(errors)
            
        except subprocess.TimeoutExpired:
            print(f"Python execution timed out for {source_file}")
        except FileNotFoundError:
            print("Python not found. Make sure it's installed and in PATH.")
        
        return diagnostics
    
    def _parse_gcc_output(self, stderr: str) -> List[CompilerDiagnostic]:
        """Parse GCC error output"""
        diagnostics = []
        
        # GCC error pattern: file:line:column: error|warning: message
        pattern = r'([^:]+):(\d+):(\d+):\s+(error|warning):\s+(.+)'
        
        for match in re.finditer(pattern, stderr):
            file, line, column, error_type, message = match.groups()
            
            diagnostic = CompilerDiagnostic(
                error_type=self._classify_error(message),
                message=message.strip(),
                file=file,
                line=int(line),
                column=int(column),
                is_error=(error_type == 'error')
            )
            diagnostics.append(diagnostic)
        
        return diagnostics
    
    def _parse_clang_output(self, stderr: str) -> List[CompilerDiagnostic]:
        """Parse Clang error output"""
        # Clang uses similar format to GCC
        return self._parse_gcc_output(stderr)
    
    def _parse_python_output(self, stderr: str) -> List[CompilerDiagnostic]:
        """Parse Python error output"""
        diagnostics = []
        
        # Python traceback pattern
        lines = stderr.split('\n')
        
        # Look for file references in traceback
        for line in lines:
            # File reference: File "filename", line line_number
            match = re.search(r'File "([^"]+)", line (\d+)', line)
            if match:
                file, line_num = match.groups()
                
                # Find the error message (usually at the end)
                error_msg = lines[-2] if len(lines) > 1 else "Unknown error"
                
                diagnostic = CompilerDiagnostic(
                    error_type=self._classify_error(error_msg),
                    message=error_msg.strip(),
                    file=file,
                    line=int(line_num),
                    column=0,
                    is_error=True
                )
                diagnostics.append(diagnostic)
                break
        
        return diagnostics
    
    def _classify_error(self, message: str) -> str:
        """Classify error type from message"""
        message_lower = message.lower()
        
        if 'undeclared' in message_lower or 'undefined' in message_lower:
            return 'undefined_variable'
        elif 'missing' in message_lower and ';' in message_lower:
            return 'missing_semicolon'
        elif 'type' in message_lower and 'mismatch' in message_lower:
            return 'type_mismatch'
        elif 'no such file' in message_lower:
            return 'missing_header'
        elif 'syntax' in message_lower:
            return 'syntax_error'
        elif 'name' in message_lower and 'not defined' in message_lower:
            return 'name_error'
        elif 'indentation' in message_lower:
            return 'indentation_error'
        elif 'attribute' in message_lower:
            return 'attribute_error'
        elif 'import' in message_lower:
            return 'import_error'
        else:
            return 'other'
    
    def add_diagnostic(self, diagnostic: CompilerDiagnostic):
        """Add diagnostic to collection"""
        self.diagnostics.append(diagnostic)
    
    def get_diagnostics(self) -> List[CompilerDiagnostic]:
        """Get all diagnostics"""
        return self.diagnostics
    
    def get_errors_only(self) -> List[CompilerDiagnostic]:
        """Get only errors (not warnings)"""
        return [d for d in self.diagnostics if d.is_error]
    
    def get_by_type(self, error_type: str) -> List[CompilerDiagnostic]:
        """Get diagnostics by type"""
        return [d for d in self.diagnostics if d.error_type == error_type]
    
    def clear(self):
        """Clear all diagnostics"""
        self.diagnostics = []
    
    def to_dict_list(self) -> List[Dict]:
        """Convert to list of dictionaries"""
        return [asdict(d) for d in self.diagnostics]
