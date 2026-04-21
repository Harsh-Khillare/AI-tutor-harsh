# Week 4: Error Taxonomy & Dataset Design

## Part 1: Compiler Error Taxonomy

### Error Classification Hierarchy

```
COMPILER ERRORS
│
├── SYNTACTIC ERRORS (Lexer/Parser Level)
│   ├── Lexical Errors
│   │   ├── Invalid token: 123abc
│   │   ├── Illegal character: @, #, etc.
│   │   └── Unclosed string: "hello
│   │
│   ├── Parsing Errors
│   │   ├── Missing semicolon: int x = 5
│   │   ├── Missing parenthesis: if x > 5 { }
│   │   ├── Missing bracket: array[0
│   │   ├── Missing operator: x = 5 y = 10;
│   │   ├── Invalid statement: 123 = x;
│   │   └── Unexpected token after expression
│   │
│   └── Grammar Errors
│       ├── Mismatched braces: { [ }
│       ├── Invalid function signature: int func() { }
│       └── Invalid body structure
│
├── SEMANTIC ERRORS (Analyzer Level)
│   ├── Name Errors (Variables)
│   │   ├── Undefined variable: printf(x); // x not declared
│   │   ├── Variable used before declaration (order matters)
│   │   ├── Variable redeclaration: int x; int x;
│   │   ├── Name not in scope: x defined in one func, used in another
│   │   ├── Typo in variable name: sum vs Sum
│   │   └── Shadow variable: local x hides global x
│   │
│   ├── Name Errors (Functions)
│   │   ├── Undefined function: my_func();
│   │   ├── Forward reference: call before declaration
│   │   ├── Function redefinition: two main() functions
│   │   ├── Typo in function name: pritnf() instead of printf()
│   │   └── Function not in scope
│   │
│   ├── Type Errors
│   │   ├── Type mismatch in assignment: int x = "hello";
│   │   ├── Type mismatch in function argument: printf("%d", "str");
│   │   ├── Type mismatch in return: return "str"; in int function
│   │   ├── Incompatible operands: "string" + 5
│   │   ├── Implicit conversion loss: float to int
│   │   ├── Invalid cast: (incompatible_type)value
│   │   └── Type size incompatibility
│   │
│   ├── Declaration Errors
│   │   ├── Missing variable declaration: use before declaring
│   │   ├── Missing function declaration: call before forward decl
│   │   ├── Missing type: say x = 5; without int
│   │   ├── Incomplete type: struct Foo; without definition
│   │   └── Missing return type: foo() { return 5; }
│   │
│   ├── Reference Errors
│   │   ├── Undefined reference (linker): symbol not found
│   │   ├── Multiple definitions (linker): symbol defined twice
│   │   ├── Circular dependency: file A includes file B, B includes A
│   │   └── Missing library: using math functions without -lm
│   │
│   └── Initialization Errors
│       ├── Uninitialized variable: int x; printf("%d", x);
│       ├── Invalid initializer: int arr[5] = "too long";
│       ├── Missing initializer for const: const int x;
│       └── Partial array initialization: int arr[10] = {1, 2};
│
├── SEMANTIC ERRORS (Python Specific)
│   ├── NameError
│   │   ├── Name not defined: print(undefined_var)
│   │   ├── Typo: print(Nam instead of Name
│   │   ├── Case sensitive: age vs Age
│   │   └── Out of scope: use x defined in another function
│   │
│   ├── TypeError
│   │   ├── Unsupported operand: "string" + 5
│   │   ├── Object not callable: calling variable like function
│   │   ├── Object not iterable: for x in 5
│   │   ├── Missing required argument: function expects 2, got 1
│   │   ├── Too many arguments: function expects 1, got 3
│   │   ├── Keyword argument errors: unknown keyword arg
│   │   └── Invalid type operation: list + string
│   │
│   ├── AttributeError
│   │   ├── Module has no attribute: import math; math.sqrtt()
│   │   ├── Object has no attribute: "hello".len_ (should be len())
│   │   ├── Typo in method name: str.uppper vs str.upper
│   │   └── Accessing undefined class attribute
│   │
│   ├── IndexError
│   │   ├── List index out of range: [1,2,3][5]
│   │   ├── String index out of range: "hello"[10]
│   │   ├── Dictionary key not found: dict[missing_key]
│   │   └── Negative index too large: "hi"[-10]
│   │
│   ├── KeyError
│   │   ├── Dictionary key missing: dict[key] where key not in dict
│   │   └── JSON key missing: json["missing_field"]
│   │
│   ├── ValueError
│   │   ├── Invalid value for operation: int("not a number")
│   │   ├── Unpacking mismatch: a, b = [1, 2, 3]
│   │   └── Invalid argument value
│   │
│   ├── IndentationError (Critical for Python)
│   │   ├── Expected indented block: function/loop with no body
│   │   ├── Unexpected indent: too much indentation
│   │   ├── Mixed tabs and spaces: inconsistent indentation
│   │   └── TabError: indentation contains tabs and spaces
│   │
│   ├── ImportError / ModuleNotFoundError
│   │   ├── Module not found: import numpyy (typo)
│   │   ├── Module not installed: import tensorflow (not installed)
│   │   ├── From import failure: from os import undefined_func
│   │   └── Circular imports
│   │
│   ├── SyntaxError (Python)
│   │   ├── Invalid syntax: if x = 5 (should be ==)
│   │   ├── Missing colon: if x > 5 print(x)
│   │   ├── Invalid assignment: 5 = x;
│   │   ├── Unexpected EOF: incomplete function
│   │   └── Invalid operator: 5 $ 3
│   │
│   └── Other Errors
│       ├── RecursionError: max recursion depth exceeded
│       ├── ZeroDivisionError: division by zero
│       ├── FileNotFoundError: file doesn't exist
│       └── PermissionError: don't have access
│
└── RUNTIME ERRORS (Beyond Scope for Now)
    ├── Segmentation fault: dereferencing NULL pointer
    ├── Buffer overflow: writing past array bounds
    ├── Division by zero: 5 / 0
    ├── Stack overflow: infinite recursion
    ├── Out of memory: allocating too much
    └── Signal errors: SIGABRT, SIGSEGV, etc.
```

---

## Error Severity Levels

```
CRITICAL
├─ Prevents compilation
├─ Must be fixed before program runs
└─ Example: undefined variable

MAJOR
├─ Compiles but may cause issues
├─ Usually warnings
└─ Example: uninitialized variable

MINOR
├─ Code style or best practice
├─ Program works but not ideal
└─ Example: unused variable (warning)

INFORMATIONAL
├─ Educational/context
├─ Helps understanding
└─ Example: implicit type conversion note
```

---

## Error Category Frequency

Based on beginner programming studies:

```
Rank | Error Type              | Frequency | Students Affected
─────┼─────────────────────────┼───────────┼──────────────────
  1  | Syntax Errors           | 35-40%    | ~95% (nearly all)
  2  | Undefined Variables     | 20-25%    | ~90%
  3  | Type Mismatch           | 15-20%    | ~70%
  4  | Missing Declarations    | 10-15%    | ~80%
  5  | Uninitialized Variables | 8-12%     | ~60%
  6  | Typos in Names          | 7-10%     | ~85%
  7  | Indentation (Python)    | 8-12%     | ~100% (Python students)
  8  | Import/Name Errors      | 5-8%      | ~50%
  9  | Scope Errors            | 3-5%      | ~40%
  10 | Other                   | 5-10%     | ~30%
```

**Key Insight:** First 3 categories = 70-85% of all beginner errors!

---

## Part 2: Dataset Design

### 2.1 Dataset Structure

```
COMPILER ERROR DATASET
│
├── Training Set (70%)
│   ├── C Errors (400 examples)
│   │   ├── Syntax Errors (140)
│   │   ├── Undefined Variables (100)
│   │   ├── Type Errors (80)
│   │   ├── Declaration Errors (50)
│   │   └── Other (30)
│   │
│   └── Python Errors (400 examples)
│       ├── Syntax/Indentation (120)
│       ├── NameError (100)
│       ├── TypeError (80)
│       ├── AttributeError (50)
│       └── Other (50)
│
├── Validation Set (15%)
│   ├── C Errors (60 examples)
│   └── Python Errors (60 examples)
│
└── Test Set (15%)
    ├── C Errors (60 examples - unseen during training)
    └── Python Errors (60 examples - unseen during training)

TOTAL: 1000 examples (500 C + 500 Python)
```

### 2.2 Entry Structure (JSON Format)

```json
{
  "id": "c_001_undefined_variable",
  "language": "c",
  "error_type": "undefined_variable",
  "error_severity": "critical",
  "error_category": "name_error",
  "source_code": {
    "filename": "program.c",
    "full_code": "#include <stdio.h>\nint main() {\n    printf(\"x = %d\\\\n\", x);\n    return 0;\n}",
    "lines": [
      "#include <stdio.h>",
      "int main() {",
      "    printf(\"x = %d\\\\n\", x);",
      "    return 0;",
      "}"
    ],
    "error_line": 3,
    "error_column": 33
  },
  
  "original_error": {
    "compiler": "gcc",
    "version": "11.0",
    "error_message": "error: 'x' undeclared (first use in this function)",
    "error_code": null,
    "full_output": "program.c: In function 'main':\nprogram.c:3:33: error: 'x' undeclared (first use in this function)\n    3 |     printf(\"x = %d\\\\n\", x);\n      |                                 ^\nprogram.c:3:33: note: 'x' is an example of a variable name found later in a file"
  },

  "explanation": {
    "what": "You used variable 'x' without declaring it first.",
    "why": "In C, every variable must be declared before it is used. Declaring a variable tells the compiler: 'This variable exists, here is its type and name.' Without declaring 'x', the compiler doesn't know what 'x' is, so it reports an error.",
    "how": "Add a declaration line before using 'x'. For example: int x = 0; or int x = 5;",
    "educational_note": "Variables are like labeled boxes. Before using a box, you need to label it and decide what type of thing goes in it (int for numbers, char for characters, etc.)."
  },

  "suggested_fixes": [
    {
      "fix_id": 1,
      "fix_type": "add_declaration",
      "description": "Declare variable inline before use",
      "corrected_code": "#include <stdio.h>\nint main() {\n    int x = 0;\n    printf(\"x = %d\\\\n\", x);\n    return 0;\n}",
      "explanation": "Added 'int x = 0;' to declare the variable with initial value 0",
      "probability": 0.95,
      "severity_addressed": "guaranteed to work"
    },
    {
      "fix_id": 2,
      "fix_type": "read_from_user",
      "description": "Read x from user input",
      "corrected_code": "#include <stdio.h>\nint main() {\n    int x;\n    printf(\"Enter x: \");\n    scanf(\"%d\", &x);\n    printf(\"x = %d\\\\n\", x);\n    return 0;\n}",
      "explanation": "Declares x and gets its value from user input. This requires reading user input with scanf.",
      "probability": 0.50,
      "severity_addressed": "works, but differs from original intent"
    }
  ],

  "context": {
    "scope_variables": ["argc", "argv"],
    "scope_functions": ["main", "printf"],
    "available_types": ["int", "char", "float", "double"],
    "code_context_before": "int main() {",
    "code_context_after": "return 0;",
    "ast_error_node": "function_call: printf"
  },

  "metadata": {
    "created_date": "2025-02-19",
    "created_by": "human_expert",
    "difficulty_level": "beginner",
    "priority": "high",
    "verified": true,
    "verified_by": "instructor",
    "related_errors": ["c_002_uninitialized_variable", "c_003_missing_declaration"]
  }
}
```

### 2.3 Dataset Statistics Target

```python
# Statistics we want to track

dataset_stats = {
    "total_examples": 1000,
    
    "by_language": {
        "c": 500,
        "python": 500
    },
    
    "by_error_type": {
        "syntax_error": 300,
        "name_error": 280,
        "type_error": 200,
        "undefined_reference": 100,
        "other": 120
    },
    
    "by_severity": {
        "critical": 600,
        "major": 300,
        "minor": 100
    },
    
    "by_difficulty": {
        "beginner": 700,
        "intermediate": 250,
        "advanced": 50
    },
    
    "quality_metrics": {
        "human_verified": "95%",
        "explanation_accuracy": ">95%",
        "fix_quality": ">90%",
        "inter_annotator_agreement": ">85%"
    },
    
    "explanation_stats": {
        "avg_explanation_length": "120 tokens",
        "avg_fix_suggestions_per_error": 2.5,
        "avg_code_example_length": "80 tokens",
        "contains_external_link": "20%"
    }
}
```

---

### 2.4 Data Collection Sources

#### Source 1: Intentionally Generated Errors (40%)
```python
# Create programs with known errors systematically

def generate_undefined_variable_errors():
    """Generate various undefined variable scenarios"""
    templates = [
        # Template 1: Simple undefined in main
        """
        #include <stdio.h>
        int main() {
            printf("%d", undefined_var);
            return 0;
        }
        """,
        
        # Template 2: Undefined in function
        """
        #include <stdio.h>
        void print_value() {
            printf("%d", x);
        }
        int main() {
            print_value();
            return 0;
        }
        """,
        
        # Template 3: Typo (similar to undefined)
        """
        #include <stdio.h>
        int main() {
            int count = 5;
            printf("%d", cunt);  // typo: cunt instead of count
            return 0;
        }
        """
    ]
    
    for template in templates:
        compile_and_capture_error(template)
        extract_context(template)
        create_explanations()
        add_to_dataset()
```

#### Source 2: Open-Source Repositories (30%)
```
- Student GitHub repositories (intro CS courses)
- Online Judge submissions with errors (CodeChef, HackerRank)
- Stack Overflow error examples + questions
- LeetCode problem discussions
```

#### Source 3: Classroom Data (20%)
```
- Actual student submission errors
- CS101 course assignments
- Programming practice problems
- Lab exercises with compilation errors
```

#### Source 4: Compiler Documentation (10%)
```
- GCC error message manual
- Clang diagnostic documentation
- Python exception documentation
- Language specification examples
```

---

### 2.5 Data Annotation Process

```
STEP 1: Error Collection
├─ Compile code, capture error
├─ Store error message + source code + context
└─ Log compiler version and flags

STEP 2: Error Classification
├─ Categorize error type (syntax, name, type, etc.)
├─ Assign severity (critical, major, minor)
├─ Assign difficulty level
└─ Cross-check with taxonomy

STEP 3: Explanation Generation & Review
├─ AI-assisted first draft of explanation
├─ Human expert reviews and refines
├─ Ensure beginner-friendly language
├─ Verify technical accuracy
└─ Add educational context

STEP 4: Fix Suggestion Generation
├─ Generate 2-5 likely fixes
├─ Test each fix to ensure it works
├─ Rank by probability/likelihood
├─ Explain why each fix works
└─ Verify fix doesn't introduce other errors

STEP 5: Quality Assurance
├─ Verify explanation is accurate
├─ Verify fixes actually resolve error
├─ Ensure beginner can understand
├─ Check for jargon and clarity
├─ Add educational notes
└─ Final approval

STEP 6: Metadata & Linking
├─ Link to related errors
├─ Tag prerequisite knowledge
├─ Add learning resources
├─ Mark verified status
└─ Record creator/reviewer
```

---

### 2.6 Dataset Versioning

```
dataset/
├── v1.0/
│   ├── train.json (800 examples)
│   ├── val.json (100 examples)
│   └── test.json (100 examples)
│
├── v1.1/ (added Python errors)
│   ├── train.json (1200 examples)
│   ├── val.json (150 examples)
│   └── test.json (150 examples)
│
└── v2.0/ (expanded + verified)
    ├── train.json (2000 examples)
    ├── val.json (300 examples)
    ├── test.json (300 examples)
    ├── README.md (documentation)
    └── stats.json (dataset statistics)
```

---

## Part 3: AST Context Mapping

### 3.1 Abstract Syntax Tree (AST) Structure for Error Context

```
Source Code:
    int main() {
        int x = 5;
        printf("%d", y);  // ERROR: y undefined
        return 0;
    }

AST Representation:
    FunctionDef (main)
    ├── ReturnType: int
    ├── Body
    │   ├── VariableDecl (x)
    │   │   ├── Type: int
    │   │   └── Initializer: 5
    │   │
    │   ├── FunctionCall (printf)
    │   │   ├── Function: printf
    │   │   ├── Arguments
    │   │   │   ├── Arg1: "%d"
    │   │   │   └── Arg2: Identifier(y) ← ERROR HERE
    │   │   │       └── Not found in scope!
    │   │   └── LineNumber: 3
    │   │
    │   └── ReturnStatement
    │       ├── Value: 0
    │       └── LineNumber: 4
```

### 3.2 Error-to-AST Node Mapping

```python
# Map compiler error to exact AST node

class ErrorContextMapper:
    def find_error_node(ast: AST, error_line: int, error_column: int):
        """Find AST node causing error"""
        node = ast.find_node_at(error_line, error_column)
        return node
    
    def get_scope_variables(node: ASTNode) -> List[str]:
        """Variables available at this point in code"""
        # Walk up AST to find enclosing scope
        scope = find_enclosing_scope(node)
        return scope.get_declared_variables()
    
    def get_scope_functions(node: ASTNode) -> List[str]:
        """Functions available at this point"""
        scope = find_enclosing_scope(node)
        return scope.get_declared_functions()
    
    def get_type_information(node: ASTNode) -> Dict:
        """Extract type information for error"""
        if node.type == "identifier":
            return {"name": node.value, "type": None, "declared": False}
        elif node.type == "binary_op":
            return {
                "operator": node.op,
                "left_type": get_type(node.left),
                "right_type": get_type(node.right)
            }
        ...
```

---

## Conclusion for Week 4

✅ Comprehensive error taxonomy created (50+ error types)  
✅ Dataset structure designed (1000 examples target)  
✅ JSON schema for dataset entries defined  
✅ Collection sources identified  
✅ Annotation process documented  
✅ AST context mapping planned  

Next: Week 5 begins collecting and storing compiler errors
