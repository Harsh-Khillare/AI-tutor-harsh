# Week 3: Requirements Analysis & System Architecture

## Software Requirement Specification (SRS)

### 1. Introduction

#### 1.1 Purpose
This document specifies all functional and non-functional requirements for an AI-powered compiler error message rewriting system. The system automatically converts cryptic compiler error messages into beginner-friendly explanations with actionable fixes.

#### 1.2 Scope
- **Systems Covered:** Error explanation generation for C and Python programs
- **Target Users:** Beginner to intermediate programming students
- **Out of Scope:** 
  - Automatic code fixing (only suggestions)
  - IDE integration (CLI-based initially)
  - Runtime error detection (focus on compile-time errors)

#### 1.3 Document Overview
This SRS contains:
- Functional requirements (what the system does)
- Non-functional requirements (how well it performs)
- System constraints
- Use cases
- Acceptance criteria

---

### 2. Functional Requirements

#### FR-1: Capture Compiler Errors
**Description:** System must capture error output from compilers

**Requirements:**
- FR-1.1: Capture GCC/Clang errors for C programs
- FR-1.2: Capture Python interpreter errors and tracebacks
- FR-1.3: Store original error message + source code + line number
- FR-1.4: Extract error type (syntax, type, undefined symbol, etc.)

**Input:** Command-line invocation, source code file
**Output:** Structured error data (type, message, location, context)

---

#### FR-2: Analyze Error Context
**Description:** System must extract surrounding code context using AST

**Requirements:**
- FR-2.1: Parse source code into Abstract Syntax Tree (AST)
- FR-2.2: Extract 5-10 lines of context around error location
- FR-2.3: Identify variables/functions in current scope
- FR-2.4: Map error to specific AST node
- FR-2.5: Extract type information for type errors

**Input:** Source code file, error line number
**Output:** Error context (surrounding code, scope, type info, AST)

---

#### FR-3: Generate Beginner-Friendly Explanation
**Description:** AI model converts error into student-friendly explanation

**Requirements:**
- FR-3.1: Rewrite error message in simple English (grade 8 level)
- FR-3.2: Generate "What" statement (what went wrong)
- FR-3.3: Generate "Why" statement (why it's an error)
- FR-3.4: Generate "How" statement (how to fix it)
- FR-3.5: Include concrete code examples in suggestions
- FR-3.6: Respect max 200 tokens per explanation (keep concise)

**Input:** Original error, error context, source code
**Output:** Structured explanation (what, why, how, example)

---

#### FR-4: Suggest Code Fixes
**Description:** System must provide actionable fix suggestions

**Requirements:**
- FR-4.1: Suggest the top 3 most likely fixes
- FR-4.2: Rank fixes by likelihood (most probable first)
- FR-4.3: Provide corrected code snippet for each fix
- FR-4.4: Explain why each fix works
- FR-4.5: Handle cases where multiple fixes are valid (e.g., use const or don't use variable)

**Input:** Error, context, error type
**Output:** List of suggested fixes with explanations

---

#### FR-5: Display Results in User-Friendly Format
**Description:** System must present results clearly to students

**Requirements:**
- FR-5.1: Show original error for reference
- FR-5.2: Show AI-generated explanation prominently
- FR-5.3: Highlight suggested fixes clearly
- FR-5.4: Color-code sections (error=red, fix=green, explanation=blue)
- FR-5.5: Option to show/hide detailed explanation levels
- FR-5.6: Support both CLI and text file output

**Input:** Error explanation data structure
**Output:** Formatted, color-coded text display

---

#### FR-6: Handle Multiple/Cascade Errors
**Description:** System must prioritize and deduplicate cascade errors

**Requirements:**
- FR-6.1: Identify cascade errors (errors caused by a single mistake)
- FR-6.2: Prioritize "root cause" errors first
- FR-6.3: Suggest fixing root cause to resolve cascade
- FR-6.4: Group related errors together
- FR-6.5: Allow user to fix and re-compile to see remaining errors

**Input:** List of compiler errors
**Output:** Prioritized error list with cascade information

---

#### FR-7: Support Multiple Programming Languages
**Description:** System must work with C and Python

**Requirements:**
- FR-7.1: Detect language from file extension (.c, .py)
- FR-7.2: Use appropriate compiler error parser per language
- FR-7.3: Use language-specific error taxonomy
- FR-7.4: Generate language-appropriate examples and suggestions

**Input:** Source code file in C or Python
**Output:** Language-specific error explanations

---

### 3. Non-Functional Requirements

#### NFR-1: Performance
- **Latency:** Error explanation generated within 2-5 seconds per error
- **Throughput:** System must handle 10+ errors in a single compile session
- **Model Response:** Neural model inference < 1 second per error
- **Memory:** Total memory usage < 2GB (reasonable for educational machines)

#### NFR-2: Accuracy
- **Explanation Correctness:** >90% of explanations should be technically accurate
- **Suggestion Quality:** >85% of suggested fixes should actually resolve the error
- **Relevance:** >80% of users should find explanation helpful
- **Measured by:** Human evaluation with 20+ students

#### NFR-3: Usability
- **Learning Curve:** Novice user can use system with <5 minutes explanation
- **Error Recovery:** If AI generates bad explanation, user can request alternative
- **Accessibility:** Support colorblind-friendly output format
- **No Installation:** Should work out-of-box without complex setup

#### NFR-4: Reliability
- **Uptime:** 99% availability (acceptable for educational tool)
- **Error Handling:** Gracefully handle edge cases (malformed errors, unknown languages)
- **Fallback:** If AI model fails, show original error + basic suggestions
- **Testing:** >80% code coverage

#### NFR-5: Security
- **Input Validation:** Sanitize compiler error strings (prevent injection)
- **Output Safety:** AI should never suggest using unsafe functions without warning
- **No Code Execution:** System should never execute user code (only compile)
- **Data Privacy:** Don't store user code/errors on remote servers (local only)

#### NFR-6: Maintainability
- **Code Quality:** Follow PEP 8 (Python), follow C11 standards
- **Documentation:** Every function documented with docstring
- **Modularity:** Components should be independently testable
- **Configuration:** Error messages and templates in config file (easy to update)

#### NFR-7: Scalability
- **Model Size:** Primary model < 1GB (fits on modest GPUs)
- **Alternative:** CPU-inference version available for low-end machines
- **Batch Processing:** Support explaining 100+ errors in batch mode
- **Future:** Architecture should support adding new languages

---

### 4. System Constraints

#### Technology Constraints
- **Primary Language:** Python 3.8+
- **ML Framework:** PyTorch or TensorFlow 2.x
- **Base Model:** T5 (pre-trained, open-source)
- **Compilers:** GCC, Clang, Python 3.x
- **OS Support:** Windows, macOS, Linux

#### Resource Constraints
- **Development:** Standard laptop (8GB RAM, no GPU required)
- **Deployment:** Target machines with 2GB+ RAM
- **Model Size:** Prefer compact models (~300MB)
- **Training:** Should complete in <24 hours on single GPU

#### Human Constraints
- **Team:** Solo developer / small team
- **Timeline:** 14 weeks
- **Budget:** Academic project (no budget)

---

### 5. Use Cases

#### UC-1: Student Gets Cryptic Error, Requests Explanation
```
Actor: Programming Student
Precondition: Student has written C/Python code with an error

Scenario:
1. Student runs program: gcc program.c
2. Gets error: "error: 'sum' undeclared (first use in this function)"
3. Runs AI tutor: ai_tutor program.c
4. System displays:
   - Original error
   - Explanation: "You used variable 'sum' without declaring it first.
                   In C, you must write: int sum; or int sum = 0;"
   - Suggested fix with corrected code
5. Student reads explanation and fixes the code
6. Compiles successfully

Postcondition: Student understands the error and knows how to fix it
```

#### UC-2: Multiple Cascade Errors
```
Actor: Programming Student
Precondition: Student code has one syntax error causing multiple errors

Scenario:
1. Compiler reports 5 errors
2. Student runs AI tutor
3. System identifies root cause (missing brace on line 3)
4. Displays: "1 root cause error + 4 cascade errors"
5. Explains root cause prominently
6. Suggests: "Fix this first. It may resolve remaining errors."
7. Student fixes root cause and recompiles
8. All cascade errors disappear

Postcondition: Student learns about error cascades
```

#### UC-3: Alternative Explanations
```
Actor: Programming Student
Precondition: Student read AI explanation but still doesn't understand

Scenario:
1. Student requests: --verbose or --alternative
2. System generates alternative explanation (different wording)
3. Shows different code examples
4. Provides links to learning resources
5. Student understands from different perspective

Postcondition: Student gets multiple views of same error
```

---

### 6. User Stories

#### US-1: Beginner Understanding
```
As a beginner programmer,
I want compiler errors explained in simple English,
So that I understand what went wrong without needing Stack Overflow
```

#### US-2: Context-Aware Fixes
```
As a student learning Python,
I want to see code examples matching my specific error,
So that I can apply the fix directly to my code
```

#### US-3: Educational Value
```
As a teacher,
I want students to learn from their errors,
So that they develop debugging skills instead of just copying fixes
```

#### US-4: Multiple Languages
```
As a student taking multiple courses (C and Python),
I want one tool that explains errors for both languages,
So that I don't need to memorize different error styles
```

---

### 7. Acceptance Criteria

#### AC-1: Accuracy
- [ ] >90% of AI explanations are technically correct (verified by instructor)
- [ ] >85% of suggested fixes actually work (test with real errors)
- [ ] No explanation contains contradictions or misleading information

#### AC-2: Usability
- [ ] 20 beginner students test system
- [ ] >80% rate explanations as "helpful" or "very helpful"
- [ ] >75% can fix error using only AI explanation (no external search)
- [ ] Average time to understand error: <5 minutes

#### AC-3: Coverage
- [ ] System handles >50 common C errors
- [ ] System handles >50 common Python errors
- [ ] Supports C syntax, semantic, and type errors
- [ ] Supports Python syntax, name, type, and attribute errors

#### AC-4: Performance
- [ ] Explanation generated within 5 seconds per error
- [ ] System memory usage <500MB during operation
- [ ] Can process 10+ errors in batch mode
- [ ] Works on machine with 2GB RAM (acceptable lag)

#### AC-5: Reliability
- [ ] System handles 95%+ of edge cases without crashing
- [ ] Graceful degradation if AI model unavailable
- [ ] No data loss or security vulnerabilities
- [ ] Test coverage >80%

---

## High-Level System Architecture

### 1. System Components

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE (CLI)                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Display: Original Error | Explanation | Suggested Fix│  │
│  └──────────────────────────────────────────────────────┘  │
└────────┬────────────────────────────────────────────────────┘
         │
         ↓
┌─────────────────────────────────────────────────────────────┐
│         ERROR PROCESSING PIPELINE                            │
│                                                              │
│  ┌──────────────┐      ┌──────────────┐   ┌────────────┐   │
│  │  Compiler    │ ──→  │Error Parser  │─→ │ Context    │   │
│  │  Error       │      │ & Extractor  │   │ Analyzer   │   │
│  │  Output      │      └──────────────┘   └────────────┘   │
│  └──────────────┘                              │             │
│                                                 ↓             │
│                                         ┌──────────────┐     │
│                                         │ Language     │     │
│                                         │ Detector     │     │
│                                         └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
         │
         ↓
┌─────────────────────────────────────────────────────────────┐
│         AI MODEL LAYER                                       │
│                                                              │
│  ┌──────────────┐         ┌────────────────────────────┐   │
│  │ T5 Encoder   │  ┌────→ │ T5 Decoder (Generate      │   │
│  │ (processes   │  │      │  what/why/how)           │   │
│  │ error+code)  │──┤      └────────────────────────────┘   │
│  └──────────────┘  │                                        │
│                    │      ┌────────────────────────────┐   │
│                    └────→ │ Fix Suggestion Module      │   │
│                           │ (rule-based + retrieval)  │   │
│                           └────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
         │
         ↓
┌─────────────────────────────────────────────────────────────┐
│         OUTPUT FORMATTING & DISPLAY                          │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Format explanation: [WHAT] [WHY] [HOW]              │  │
│  │ Color-code sections                                  │  │
│  │ Add code examples                                    │  │
│  │ Rank fix suggestions by probability                 │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### 2. Detailed Component Architecture

#### 2.1 Compiler Error Capturer
```python
# Captures and normalizes compiler output

Class CompilerErrorCapturer:
    - capture_error_from_command(cmd: str) → List[Error]
    - parse_gcc_error(error_str: str) → Error
    - parse_python_error(traceback: str) → Error
    - parse_clang_error(error_str: str) → Error
    
Error Structure:
    - error_id: str (unique ID)
    - type: str (syntax, type, undefined, etc.)
    - message: str (original error message)
    - file: str (source file path)
    - line: int (line number)
    - column: int (column number, optional)
    - language: str (c, python)
    - full_output: str (complete compiler output)
```

#### 2.2 Context Analyzer
```python
# Extracts surrounding code and builds AST

Class ContextAnalyzer:
    - extract_context(file: str, line: int, window: int) 
        → ContextInfo
    - build_ast(code: str, language: str) → AST
    - extract_scope(ast: AST, line: int) → Scope
    - extract_available_symbols(scope: Scope) → List[str]
    - analyze_types(ast: AST, error_line: int) → TypeInfo
    
ContextInfo:
    - code_before: str (lines before error)
    - error_line: str (the line with error)
    - code_after: str (lines after error)
    - scope_variables: List[str]
    - scope_functions: List[str]
    - type_info: Dict[str, Type]
```

#### 2.3 Language Detector
```python
Class LanguageDetector:
    - detect_from_file(file_path: str) → Language
    - detect_from_error(error: Error) → Language
    - infer_from_error_message(msg: str) → Language (fallback)
    
Language Enum:
    - LANGUAGE.C
    - LANGUAGE.PYTHON
    - LANGUAGE.UNKNOWN
```

#### 2.4 AI Model (Error Rewriter)
```python
# Fine-tuned T5 model

Class T5ErrorRewriter:
    - __init__(model_path: str)
    - generate_explanation(error: Error, context: ContextInfo) 
        → Explanation
    - generate_what_statement(error: Error) → str
    - generate_why_statement(error: Error, context: ContextInfo) → str
    - generate_how_statement(error: Error, context: ContextInfo) → str
    
Explanation:
    - what: str ("You used variable 'x' without declaring it")
    - why: str ("Variables must be declared before use")
    - how: str ("Add: int x = 0;")
    - confidence: float (0.0-1.0)
    - source_model: str ("t5-base-finetune")
```

#### 2.5 Fix Suggestion Engine
```python
# Suggests concrete fixes

Class FixSuggestionEngine:
    - suggest_fixes(error: Error, context: ContextInfo) 
        → List[Fix]
    - rank_fixes(fixes: List[Fix]) → List[Fix]
    
Fix:
    - fix_id: int (1, 2, 3...)
    - description: str ("Add initialization")
    - corrected_code: str ("int x = 0;")
    - explanation: str ("Why this fix works")
    - probability: float (0.95, 0.80, 0.50)
    - severity_addressed: str ("undefined variable")
```

#### 2.6 Output Formatter
```python
# Formats results for human reading

Class OutputFormatter:
    - format_for_cli(error: Error, explanation: Explanation, 
                      fixes: List[Fix]) → str
    - colorize_output(text: str) → str
    - generate_report(errors: List[Error], 
                      explanations: List[Explanation],
                      fixes: List[List[Fix]]) → str
    - export_to_file(formatted_output: str, 
                     file_path: str) → None
```

### 3. Data Flow

```
1. INPUT STAGE
   Source Code File (.c or .py)
        ↓
   [User runs: ai_tutor program.c]

2. COMPILATION STAGE
   Source Code → Compiler (gcc/clang/python)
        ↓
   Compiler Output (error messages)

3. PARSING STAGE
   Raw Compiler Output
        ↓
   CompilerErrorCapturer.parse()
        ↓
   Structured Error Objects

4. CONTEXT EXTRACTION
   Source Code + Error Location
        ↓
   ContextAnalyzer.extract_context()
        ↓
   ContextInfo (surrounding code, AST, scope)

5. LANGUAGE DETECTION
   File Extension or Error Message
        ↓
   LanguageDetector.detect()
        ↓
   Language Identification

6. AI REWRITING
   Error + Context + Language
        ↓
   T5ErrorRewriter.generate_explanation()
        ↓
   Explanation (what, why, how)

7. FIX SUGGESTION
   Error + Context + Explanation
        ↓
   FixSuggestionEngine.suggest_fixes()
        ↓
   List of Suggested Fixes (ranked)

8. FORMATTING
   Error + Explanation + Fixes
        ↓
   OutputFormatter.format_for_cli()
        ↓
   Beautified, Color-Coded Output

9. DISPLAY
   Formatted Output
        ↓
   [Display to user on CLI]
```

### 4. System Interaction Flow

```
User Terminal
    │
    ├─→ $ ai_tutor program.c
    │
    ├─→ [System captures compiler output]
    │
    ├─→ [Parses and structures errors]
    │
    ├─→ [Extracts code context for each error]
    │
    ├─→ [Feeds to T5 model + fix engine]
    │
    ├─→ [Generates explanations + suggestions]
    │
    └─→ [Displays beautiful, color-coded output]
    
User reads explanation:
    ├─→ Understands what went wrong
    ├─→ Learns why it's an error
    ├─→ Gets concrete fix suggestions
    └─→ Edits code and recompiles

Repeat until errors fixed
```

---

## Conclusion for Week 3

✅ Comprehensive requirements documented  
✅ System architecture designed with clear components  
✅ Data flow defined  
✅ Success criteria established  
✅ Use cases and user stories identified  

Next: Week 4 will define error taxonomy and dataset design
