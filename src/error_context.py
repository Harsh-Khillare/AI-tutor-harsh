"""Error Context Extraction Module"""

import re
import ast
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class ErrorContext:
    """Context information around an error"""
    error_line: str
    surrounding_lines: List[str]
    variable_scope: Dict[str, str]  # variable -> type mapping
    function_context: Optional[str]  # function name containing error
    available_variables: List[str]
    imports: List[str]
    
    def to_dict(self) -> Dict:
        return {
            "error_line": self.error_line,
            "surrounding_lines": self.surrounding_lines,
            "variable_scope": self.variable_scope,
            "function_context": self.function_context,
            "available_variables": self.available_variables,
            "imports": self.imports
        }


class CContextExtractor:
    """Extracts context from C/C++ code snippets"""
    
    @staticmethod
    def extract_context(code: str, error_line_num: int) -> ErrorContext:
        """Extract context around an error in C code"""
        lines = code.split('\n')
        
        # Get surrounding lines (±3 lines)
        start_idx = max(0, error_line_num - 4)
        end_idx = min(len(lines), error_line_num + 3)
        surrounding = lines[start_idx:end_idx]
        
        error_line = lines[error_line_num - 1] if error_line_num <= len(lines) else ""
        
        # Extract variable declarations
        var_scope = CContextExtractor._extract_variables(code)
        
        # Extract function context
        func_context = CContextExtractor._extract_function_context(code, error_line_num)
        
        # Extract includes
        imports = CContextExtractor._extract_includes(code)
        
        # Get available variables at error line
        available_vars = list(var_scope.keys())
        
        return ErrorContext(
            error_line=error_line,
            surrounding_lines=surrounding,
            variable_scope=var_scope,
            function_context=func_context,
            available_variables=available_vars,
            imports=imports
        )
    
    @staticmethod
    def _extract_variables(code: str) -> Dict[str, str]:
        """Extract variable declarations and their types"""
        var_pattern = r'(\w+)\s+(\w+)\s*[=;]'
        matches = re.findall(var_pattern, code)
        return {var: var_type for var_type, var in matches}
    
    @staticmethod
    def _extract_function_context(code: str, line_num: int) -> Optional[str]:
        """Extract function name containing the error"""
        # Simple regex to find function names
        func_pattern = r'(\w+)\s+(\w+)\s*\([^)]*\)\s*{(.*)}'
        lines = code.split('\n')
        
        # Look backwards from error line to find function
        for i in range(line_num - 1, -1, -1):
            if '{' in lines[i]:
                match = re.search(r'(\w+)\s+(\w+)\s*\(', '\n'.join(lines[max(0, i-2):i+1]))
                if match:
                    return match.group(2)
        return None
    
    @staticmethod
    def _extract_includes(code: str) -> List[str]:
        """Extract include directives"""
        include_pattern = r'#include\s*[<"]([^>"]+)[>"]'
        return re.findall(include_pattern, code)


class PythonContextExtractor:
    """Extracts context from Python code snippets"""
    
    @staticmethod
    def extract_context(code: str, error_line_num: int) -> ErrorContext:
        """Extract context around an error in Python code"""
        lines = code.split('\n')
        
        # Get surrounding lines
        start_idx = max(0, error_line_num - 4)
        end_idx = min(len(lines), error_line_num + 3)
        surrounding = lines[start_idx:end_idx]
        
        error_line = lines[error_line_num - 1] if error_line_num <= len(lines) else ""
        
        # Extract variables and functions using AST
        try:
            tree = ast.parse(code)
            var_scope = PythonContextExtractor._extract_ast_variables(tree)
            function_context = PythonContextExtractor._extract_function_containing_line(tree, error_line_num)
            imports = PythonContextExtractor._extract_ast_imports(tree)
        except SyntaxError:
            # If parsing fails, fallback to regex
            var_scope = {}
            function_context = None
            imports = []
        
        available_vars = list(var_scope.keys())
        
        return ErrorContext(
            error_line=error_line,
            surrounding_lines=surrounding,
            variable_scope=var_scope,
            function_context=function_context,
            available_variables=available_vars,
            imports=imports
        )
    
    @staticmethod
    def _extract_ast_variables(tree: ast.AST) -> Dict[str, str]:
        """Extract variables from AST"""
        variables = {}
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        variables[target.id] = "variable"
            elif isinstance(node, ast.FunctionDef):
                for arg in node.args.args:
                    variables[arg.arg] = "parameter"
        
        return variables
    
    @staticmethod
    def _extract_function_containing_line(tree: ast.AST, line_num: int) -> Optional[str]:
        """Find function containing specific line"""
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if hasattr(node, 'lineno') and hasattr(node, 'end_lineno'):
                    if node.lineno <= line_num <= node.end_lineno:
                        return node.name
        return None
    
    @staticmethod
    def _extract_ast_imports(tree: ast.AST) -> List[str]:
        """Extract imports from AST"""
        imports = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)
        
        return imports


class ContextExtractor:
    """Unified context extractor"""
    
    @staticmethod
    def extract(code: str, error_line_num: int, language: str = "c") -> ErrorContext:
        """Extract context based on language"""
        if language.lower() in ["c", "cpp", "c++"]:
            return CContextExtractor.extract_context(code, error_line_num)
        elif language.lower() == "python":
            return PythonContextExtractor.extract_context(code, error_line_num)
        else:
            raise ValueError(f"Unsupported language: {language}")
    
    @staticmethod
    def format_context_for_model(context: ErrorContext) -> str:
        """Format context as string for model input"""
        parts = []
        
        if context.imports:
            parts.append(f"Imports: {', '.join(context.imports)}")
        
        if context.function_context:
            parts.append(f"Function: {context.function_context}()")
        
        if context.available_variables:
            parts.append(f"Available variables: {', '.join(context.available_variables)}")
        
        if context.variable_scope:
            scope_str = ", ".join([f"{k}({v})" for k, v in context.variable_scope.items()])
            parts.append(f"Variable scope: {scope_str}")
        
        parts.append(f"Error line: {context.error_line.strip()}")
        
        return " | ".join(parts)
