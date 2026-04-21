"""Error Generator Module - Creates synthetic compiler errors"""

import json
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
from enum import Enum


class ErrorType(Enum):
    """Classification of error types"""
    # C/C++ Errors
    UNDEFINED_VARIABLE = "undefined_variable"
    MISSING_SEMICOLON = "missing_semicolon"
    TYPE_MISMATCH = "type_mismatch"
    MISSING_HEADER = "missing_header"
    SYNTAX_ERROR = "syntax_error"
    
    # Python Errors
    NAME_ERROR = "name_error"
    INDENTATION_ERROR = "indentation_error"
    TYPE_ERROR = "type_error"
    ATTRIBUTE_ERROR = "attribute_error"
    IMPORT_ERROR = "import_error"


@dataclass
class CompilerError:
    """Represents a compiler error with context"""
    error_type: str
    original_message: str
    code_snippet: str
    line_number: int
    column_number: int
    explanation: Optional[str] = None
    language: str = "c"
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return asdict(self)
    
    def to_json(self) -> str:
        """Convert to JSON string"""
        return json.dumps(self.to_dict())


class CErrorGenerator:
    """Generates synthetic C/C++ compiler errors"""
    
    @staticmethod
    def undefined_variable(variable_name: str = "x", line: int = 5) -> CompilerError:
        """Generate undefined variable error"""
        code = f"""#include <stdio.h>

int main() {{
    int result;
    result = {variable_name} + 10;  // Line {line}
    printf("%d\\n", result);
    return 0;
}}"""
        
        message = f"error: '{variable_name}' was not declared in this scope"
        explanation = f"The variable '{variable_name}' is used on line {line} but was never defined. " \
                     f"You need to declare the variable with its type (e.g., 'int {variable_name};') " \
                     f"before using it."
        
        return CompilerError(
            error_type="undefined_variable",
            original_message=message,
            code_snippet=code,
            line_number=line,
            column_number=15,
            explanation=explanation,
            language="c"
        )
    
    @staticmethod
    def missing_semicolon(line: int = 4) -> CompilerError:
        """Generate missing semicolon error"""
        code = f"""#include <stdio.h>

int main() {{
    int x = 5  // Line {line} - missing semicolon
    printf("%d\\n", x);
    return 0;
}}"""
        
        message = "error: expected ';' before 'printf'"
        explanation = "Line 4 is missing a semicolon at the end. In C, most statements must end with a semicolon (;). " \
                     "Add a semicolon after 'int x = 5'."
        
        return CompilerError(
            error_type="missing_semicolon",
            original_message=message,
            code_snippet=code,
            line_number=line,
            column_number=14,
            explanation=explanation,
            language="c"
        )
    
    @staticmethod
    def type_mismatch(var1: str = "x", type1: str = "int", type2: str = "char*") -> CompilerError:
        """Generate type mismatch error"""
        code = f"""#include <stdio.h>

int main() {{
    {type1} {var1} = 5;
    {var1} = "hello";  // Type mismatch
    return 0;
}}"""
        
        message = f"warning: assignment to '{type1}' from '{type2}'"
        explanation = f"You're trying to assign a {type2} value to a {type1} variable. " \
                     f"These types are incompatible. Either change the variable type or the assigned value."
        
        return CompilerError(
            error_type="type_mismatch",
            original_message=message,
            code_snippet=code,
            line_number=5,
            column_number=6,
            explanation=explanation,
            language="c"
        )
    
    @staticmethod
    def missing_header(header: str = "stdio.h") -> CompilerError:
        """Generate missing header error"""
        code = f"""#include <{header}>

int main() {{
    // Missing header
}}"""
        
        message = f"fatal error: {header}: No such file or directory"
        explanation = f"The header file <{header}> cannot be found. This usually means " \
                     f"the file doesn't exist or the include path is wrong. " \
                     f"Common causes: typo in filename, or the library isn't installed."
        
        return CompilerError(
            error_type="missing_header",
            original_message=message,
            code_snippet=code,
            line_number=1,
            column_number=1,
            explanation=explanation,
            language="c"
        )


class PythonErrorGenerator:
    """Generates synthetic Python errors"""
    
    @staticmethod
    def name_error(var_name: str = "undefined_var") -> CompilerError:
        """Generate NameError"""
        code = f"""def calculate():
    result = {var_name} * 2
    return result

print(calculate())
"""
        
        message = f"NameError: name '{var_name}' is not defined"
        explanation = f"The variable '{var_name}' is used but never defined. " \
                     f"Either define it first with '{var_name} = <value>' or pass it as a function argument."
        
        return CompilerError(
            error_type="name_error",
            original_message=message,
            code_snippet=code,
            line_number=2,
            column_number=15,
            explanation=explanation,
            language="python"
        )
    
    @staticmethod
    def indentation_error() -> CompilerError:
        """Generate IndentationError"""
        code = """def greet(name):
print(f"Hello, {name}")  # Wrong indentation
    return True
"""
        
        message = "IndentationError: expected an indented block"
        explanation = "The code inside the function (after the colon) must be indented. " \
                     "In Python, indentation matters and defines code blocks. Indent the line with spaces or tabs."
        
        return CompilerError(
            error_type="indentation_error",
            original_message=message,
            code_snippet=code,
            line_number=2,
            column_number=1,
            explanation=explanation,
            language="python"
        )
    
    @staticmethod
    def type_error() -> CompilerError:
        """Generate TypeError"""
        code = """numbers = [1, 2, 3]
result = numbers + " strings"
"""
        
        message = "TypeError: can only concatenate list (not 'str') to list"
        explanation = "You cannot combine a list with a string using +. " \
                     "In Python, both operands of + must be compatible types (both lists, both strings, etc)."
        
        return CompilerError(
            error_type="type_error",
            original_message=message,
            code_snippet=code,
            line_number=2,
            column_number=10,
            explanation=explanation,
            language="python"
        )
    
    @staticmethod
    def attribute_error() -> CompilerError:
        """Generate AttributeError"""
        code = """text = "hello"
result = text.append("world")
"""
        
        message = "AttributeError: 'str' object has no attribute 'append'"
        explanation = "Strings don't have an 'append' method. That method belongs to lists. " \
                     "If you need to add to a string, use concatenation: text + 'world'"
        
        return CompilerError(
            error_type="attribute_error",
            original_message=message,
            code_snippet=code,
            line_number=2,
            column_number=10,
            explanation=explanation,
            language="python"
        )


class ErrorDataset:
    """Collection of errors for training and evaluation"""
    
    def __init__(self):
        self.errors: List[CompilerError] = []
    
    def add_error(self, error: CompilerError):
        """Add error to dataset"""
        self.errors.append(error)
    
    def generate_default_dataset(self) -> List[CompilerError]:
        """Generate default dataset with common errors"""
        errors = []
        
        # C Errors
        for i in range(5):
            errors.append(CErrorGenerator.undefined_variable(f"var{i}", 5 + i))
        
        errors.append(CErrorGenerator.missing_semicolon())
        
        for i in range(3):
            errors.append(CErrorGenerator.type_mismatch(f"x{i}", "int", "char*"))
        
        errors.append(CErrorGenerator.missing_header("stdio.h"))
        errors.append(CErrorGenerator.missing_header("math.h"))
        
        # Python Errors
        for i in range(5):
            errors.append(PythonErrorGenerator.name_error(f"var{i}"))
        
        errors.append(PythonErrorGenerator.indentation_error())
        errors.append(PythonErrorGenerator.type_error())
        errors.append(PythonErrorGenerator.attribute_error())
        
        self.errors.extend(errors)
        return self.errors
    
    def save_to_json(self, filepath: str):
        """Save dataset to JSON file"""
        data = [error.to_dict() for error in self.errors]
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_from_json(self, filepath: str):
        """Load dataset from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        self.errors = [CompilerError(**item) for item in data]
        return self.errors
    
    def __len__(self) -> int:
        return len(self.errors)
    
    def __getitem__(self, idx: int) -> CompilerError:
        return self.errors[idx]
