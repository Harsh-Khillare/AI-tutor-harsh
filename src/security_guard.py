"""Security Guard Module - Validates AI suggestions for safety"""

import re
from typing import Tuple, List


class SecurityGuard:
    """Validates AI-generated suggestions for security issues"""
    
    # Dangerous functions to watch out for
    DANGEROUS_FUNCTIONS = {
        'strcpy': 'Use strcpy_s or strncpy instead (buffer overflow risk)',
        'strcat': 'Use strcat_s or strncat instead (buffer overflow risk)',
        'sprintf': 'Use snprintf instead (buffer overflow risk)',
        'scanf': 'Use scanf_s or fgets + sscanf instead (input validation risk)',
        'gets': 'Use fgets instead (buffer overflow risk)',
        'strncpy': 'Ensure proper null termination',
        'strtok': 'Not thread-safe; consider strtok_r or similar',
        'system': 'Avoid system calls; use safer alternatives',
        'exec': 'Subprocess execution; validate inputs carefully',
        'eval': 'Never use eval on untrusted input',
        'pickle': 'Unpickling untrusted data can execute code',
        'exec': 'Never exec untrusted code',
        '__import__': 'Dynamic imports of untrusted modules',
    }
    
    # Dangerous patterns in C
    DANGEROUS_C_PATTERNS = [
        r'strcpy\s*\(',
        r'strcat\s*\(',
        r'sprintf\s*\(',
        r'gets\s*\(',
        r'scanf\s*\(',
        r'system\s*\(',
        r'fork\s*\(',
        r'exec\w+\s*\(',
    ]
    
    # Dangerous patterns in Python
    DANGEROUS_PYTHON_PATTERNS = [
        r'eval\s*\(',
        r'exec\s*\(',
        r'__import__\s*\(',
        r'pickle\.loads\s*\(',
        r'subprocess\.call\s*\(',
        r'os\.system\s*\(',
    ]
    
    # SQL injection patterns
    SQL_INJECTION_PATTERNS = [
        r'SELECT.*FROM.*WHERE.*"?\s*\+',
        r"SELECT.*FROM.*WHERE.*'\s*\+",
        r'query\s*=.*\+.*variable',
        r'sql.*=.*f".*{',
    ]
    
    @staticmethod
    def is_safe(suggestion: str, language: str = "c") -> Tuple[bool, str]:
        """
        Check if suggestion is safe
        
        Args:
            suggestion: The suggested code/fix
            language: Programming language (c, python)
        
        Returns:
            Tuple of (is_safe, reason_if_unsafe)
        """
        # Check for dangerous functions
        for func, reason in SecurityGuard.DANGEROUS_FUNCTIONS.items():
            if func in suggestion.lower():
                return False, f"Uses potentially dangerous function '{func}': {reason}"
        
        # Language-specific checks
        if language.lower() in ["c", "cpp", "c++"]:
            return SecurityGuard._check_c_safety(suggestion)
        elif language.lower() == "python":
            return SecurityGuard._check_python_safety(suggestion)
        
        return True, ""
    
    @staticmethod
    def _check_c_safety(suggestion: str) -> Tuple[bool, str]:
        """Check C/C++ code for safety issues"""
        
        # Check for dangerous patterns
        for pattern in SecurityGuard.DANGEROUS_C_PATTERNS:
            if re.search(pattern, suggestion, re.IGNORECASE):
                return False, f"Contains dangerous pattern: {pattern}"
        
        # Check for buffer overflow patterns
        if re.search(r'array\s*\[|malloc|free', suggestion, re.IGNORECASE):
            if not re.search(r'size|length|bounds|check', suggestion, re.IGNORECASE):
                return False, "Memory allocation without bounds checking"
        
        # Check for uninitialized pointer deref
        if re.search(r'\*\w+\s*=', suggestion) and not re.search(r'malloc|new|NULL', suggestion):
            return False, "Pointer assignment without initialization"
        
        return True, ""
    
    @staticmethod
    def _check_python_safety(suggestion: str) -> Tuple[bool, str]:
        """Check Python code for safety issues"""
        
        # Check for dangerous patterns
        for pattern in SecurityGuard.DANGEROUS_PYTHON_PATTERNS:
            if re.search(pattern, suggestion, re.IGNORECASE):
                return False, f"Contains dangerous pattern: {pattern}"
        
        # Check for SQL injection
        for pattern in SecurityGuard.SQL_INJECTION_PATTERNS:
            if re.search(pattern, suggestion, re.IGNORECASE):
                return False, "Potential SQL injection vulnerability"
        
        # Check for dynamic code execution
        if re.search(r'compile\s*\(|globals\s*\(|locals\s*\(', suggestion):
            return False, "Dynamic code execution without validation"
        
        return True, ""
    
    @staticmethod
    def sanitize_suggestion(suggestion: str, language: str = "c") -> str:
        """
        Sanitize suggestion by removing/modifying dangerous elements
        
        Args:
            suggestion: Original suggestion
            language: Programming language
        
        Returns:
            Sanitized suggestion with warnings
        """
        is_safe, reason = SecurityGuard.is_safe(suggestion, language)
        
        if is_safe:
            return suggestion
        
        # Add security warning
        warning = f"\n⚠️ SECURITY WARNING: {reason}\n"
        warning += "This suggestion may have security implications. Please review carefully.\n"
        
        return warning + suggestion
    
    @staticmethod
    def validate_batch(suggestions: List[str], language: str = "c") -> List[Tuple[bool, str]]:
        """
        Validate batch of suggestions
        
        Args:
            suggestions: List of suggestions
            language: Programming language
        
        Returns:
            List of (is_safe, reason) tuples
        """
        return [SecurityGuard.is_safe(suggestion, language) for suggestion in suggestions]
    
    @staticmethod
    def get_security_report(suggestion: str, language: str = "c") -> str:
        """
        Get detailed security report
        
        Args:
            suggestion: Code suggestion
            language: Programming language
        
        Returns:
            Security report string
        """
        is_safe, reason = SecurityGuard.is_safe(suggestion, language)
        
        report = f"\n{'='*60}\n"
        report += "SECURITY ANALYSIS REPORT\n"
        report += f"{'='*60}\n"
        report += f"Language: {language}\n"
        report += f"Safety Status: {'✓ SAFE' if is_safe else '✗ UNSAFE'}\n"
        
        if not is_safe:
            report += f"Reason: {reason}\n"
        
        report += f"\nSuggestion:\n{suggestion}\n"
        report += f"{'='*60}\n"
        
        return report
