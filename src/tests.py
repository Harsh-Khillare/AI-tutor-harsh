"""Test Suite for AI Error Tutor"""

import pytest
import json
import os
import tempfile
from pathlib import Path

from .config import TrainingConfig, ModelConfig, DataConfig
from .error_generator import CErrorGenerator, PythonErrorGenerator, ErrorDataset, ErrorType, CompilerError
from .error_context import CContextExtractor, PythonContextExtractor, ErrorContext
from .dataset import DataPoint, DataPreprocessor
from .error_collector import CompilerDiagnostic, CompilerErrorCollector
from .security_guard import SecurityGuard


class TestErrorGenerator:
    """Test error generation"""
    
    def test_c_undefined_variable(self):
        error = CErrorGenerator.undefined_variable("x", 5)
        assert error.error_type == "undefined_variable"
        assert "'x'" in error.original_message
        assert error.line_number == 5
        assert error.language == "c"
    
    def test_c_missing_semicolon(self):
        error = CErrorGenerator.missing_semicolon()
        assert error.error_type == "missing_semicolon"
        assert ";" in error.original_message
    
    def test_c_type_mismatch(self):
        error = CErrorGenerator.type_mismatch("x", "int", "char*")
        assert error.error_type == "type_mismatch"
        assert "int" in error.original_message
    
    def test_python_name_error(self):
        error = PythonErrorGenerator.name_error("var")
        assert error.error_type == "name_error"
        assert "'var'" in error.original_message
        assert error.language == "python"
    
    def test_python_indentation_error(self):
        error = PythonErrorGenerator.indentation_error()
        assert error.error_type == "indentation_error"
        assert "Indentation" in error.original_message
    
    def test_error_dataset(self):
        dataset = ErrorDataset()
        errors = dataset.generate_default_dataset()
        assert len(errors) > 0
        assert all(isinstance(e, CompilerError) for e in errors)


class TestErrorContext:
    """Test context extraction"""
    
    def test_c_context_extraction(self):
        code = """#include <stdio.h>

int main() {
    int x = 5;
    int result = x + 10;
    printf("%d\\n", result);
    return 0;
}"""
        
        context = CContextExtractor.extract_context(code, 5)
        assert context.error_line != ""
        assert "x" in context.available_variables
    
    def test_python_context_extraction(self):
        code = """def calculate():
    result = x * 2
    return result

print(calculate())
"""
        
        context = PythonContextExtractor.extract_context(code, 2)
        assert context.function_context == "calculate"
        assert context.error_line != ""


class TestDataPreprocessor:
    """Test data preprocessing"""
    
    def test_normalize_error_message(self):
        message = "UNDEFINED REFERENCE to `main'"
        normalized = DataPreprocessor.normalize_error_message(message)
        assert normalized == normalized.lower()
    
    def test_simplify_explanation(self):
        explanation = "uninitialized variable causing segmentation fault"
        simplified = DataPreprocessor.simplify_explanation_for_beginners(explanation)
        assert "wasn't given an initial value" in simplified
        assert "memory error" in simplified


class TestSecurityGuard:
    """Test security validation"""
    
    def test_safe_c_code(self):
        safe_code = "int x = 5;\nprintf(\"%d\", x);"
        is_safe, reason = SecurityGuard.is_safe(safe_code, "c")
        assert is_safe
    
    def test_unsafe_c_code_strcpy(self):
        unsafe_code = "strcpy(dest, src);"
        is_safe, reason = SecurityGuard.is_safe(unsafe_code, "c")
        assert not is_safe
        assert "strcpy" in reason
    
    def test_unsafe_c_code_gets(self):
        unsafe_code = "gets(buffer);"
        is_safe, reason = SecurityGuard.is_safe(unsafe_code, "c")
        assert not is_safe
    
    def test_safe_python_code(self):
        safe_code = "x = 5\ny = x * 2"
        is_safe, reason = SecurityGuard.is_safe(safe_code, "python")
        assert is_safe
    
    def test_unsafe_python_eval(self):
        unsafe_code = "eval(user_input)"
        is_safe, reason = SecurityGuard.is_safe(unsafe_code, "python")
        assert not is_safe
        assert "eval" in reason.lower()
    
    def test_security_report(self):
        code = "strcpy(dest, src);"
        report = SecurityGuard.get_security_report(code, "c")
        assert "UNSAFE" in report
        assert "strcpy" in report


class TestErrorCollector:
    """Test error collection"""
    
    def test_collector_initialization(self):
        collector = CompilerErrorCollector()
        assert len(collector.get_diagnostics()) == 0
    
    def test_add_diagnostic(self):
        collector = CompilerErrorCollector()
        diagnostic = CompilerDiagnostic(
            error_type="undefined_variable",
            message="'x' was not declared",
            file="test.c",
            line=5,
            column=10
        )
        collector.add_diagnostic(diagnostic)
        assert len(collector.get_diagnostics()) == 1
    
    def test_get_errors_only(self):
        collector = CompilerErrorCollector()
        error = CompilerDiagnostic(
            error_type="syntax_error",
            message="Syntax error",
            file="test.c",
            line=1,
            column=1,
            is_error=True
        )
        warning = CompilerDiagnostic(
            error_type="unused_variable",
            message="Unused variable",
            file="test.c",
            line=2,
            column=1,
            is_error=False
        )
        collector.add_diagnostic(error)
        collector.add_diagnostic(warning)
        
        errors = collector.get_errors_only()
        assert len(errors) == 1
        assert errors[0].is_error
    
    def test_get_by_type(self):
        collector = CompilerErrorCollector()
        d1 = CompilerDiagnostic(
            error_type="undefined_variable",
            message="Undefined",
            file="test.c",
            line=1,
            column=1
        )
        d2 = CompilerDiagnostic(
            error_type="missing_semicolon",
            message="Missing ;",
            file="test.c",
            line=2,
            column=1
        )
        collector.add_diagnostic(d1)
        collector.add_diagnostic(d2)
        
        undefined = collector.get_by_type("undefined_variable")
        assert len(undefined) == 1
        assert undefined[0].error_type == "undefined_variable"


class TestConfiguration:
    """Test configuration"""
    
    def test_default_training_config(self):
        config = TrainingConfig()
        assert config.learning_rate == 1e-4
        assert config.batch_size == 8
        assert config.num_epochs == 3
    
    def test_default_model_config(self):
        config = ModelConfig()
        assert config.model_name == "t5-base"
        assert config.model_size == "base"
    
    def test_default_data_config(self):
        config = DataConfig()
        assert config.train_split == 0.7
        assert config.val_split == 0.15
        assert config.test_split == 0.15


def run_tests():
    """Run all tests"""
    pytest.main([__file__, "-v"])


if __name__ == "__main__":
    run_tests()
