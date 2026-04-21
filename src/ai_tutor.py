"""AI Tutor Module - Generates educational explanations for errors"""

import time
from typing import Optional, List, Dict, Tuple
from datetime import datetime
from .model import T5ErrorExplainer
from .error_context import ContextExtractor, ErrorContext
from .security_guard import SecurityGuard
from .error_collector import CompilerDiagnostic


class ExplanationCache:
    """Simple cache for explanations to avoid redundant generations"""
    
    def __init__(self, max_size: int = 1000):
        self.cache: Dict[str, str] = {}
        self.max_size = max_size
    
    def get(self, key: str) -> Optional[str]:
        """Get cached explanation"""
        return self.cache.get(key)
    
    def put(self, key: str, value: str):
        """Store explanation in cache"""
        if len(self.cache) >= self.max_size:
            # Simple eviction: remove first item
            first_key = next(iter(self.cache))
            del self.cache[first_key]
        self.cache[key] = value
    
    def clear(self):
        """Clear cache"""
        self.cache.clear()
    
    def stats(self) -> Dict:
        """Get cache statistics"""
        return {
            'size': len(self.cache),
            'max_size': self.max_size,
            'utilization': len(self.cache) / self.max_size * 100
        }


class AITutor:
    def explain_diagnostic(self, diagnostic, code, educational_level, user_profile=None):
        """Generate a full explanation dict for a diagnostic object."""
        # Extract context
        try:
            context = ContextExtractor.extract_context(code, diagnostic.line)
            context_str = code
        except Exception:
            context = None
            context_str = code

        # Generate explanation
        explanation = self.explain_error(
            diagnostic.message,
            context_str,
            diagnostic.file.split('.')[-1] if hasattr(diagnostic, 'file') else 'python',
            educational_level,
            user_profile=user_profile
        )

        # Check security
        is_safe, safety_reason = SecurityGuard.is_safe(diagnostic.message, diagnostic.file.split('.')[-1] if hasattr(diagnostic, 'file') else 'python')

        result = {
            'error_type': getattr(diagnostic, 'error_type', None),
            'original_message': getattr(diagnostic, 'message', None),
            'explanation': explanation,
            'file': getattr(diagnostic, 'file', None),
            'line': getattr(diagnostic, 'line', None),
            'column': getattr(diagnostic, 'column', None),
            'context': context.to_dict() if context else None,
            'is_secure': is_safe,
            'security_note': safety_reason if not is_safe else None,
            'timestamp': datetime.now().isoformat()
        }
        self.stats['errors_processed'] += 1
        return result
    def get_hint_for_diagnostic(self, diagnostic, code, educational_level):
        """Generate a simple hint for the error for tutorial mode."""
        # Basic mapping for demo; can be expanded
        error_type = getattr(diagnostic, 'error_type', '')
        if error_type == 'undefined_variable':
            return "Check if you declared the variable before using it."
        elif error_type == 'missing_semicolon':
            return "Did you forget a semicolon at the end of the line?"
        elif error_type == 'type_mismatch':
            return "Are you assigning a value of the wrong type?"
        elif error_type == 'name_error':
            return "Is the variable name spelled correctly and defined?"
        else:
            return "Review the error message and code context for clues."
    
    def __init__(
        self,
        model_name: str = "t5-base",
        device: str = "cuda",
        use_cache: bool = True,
        cache_size: int = 1000
    ):
        """
        Initialize AI Tutor
        
        Args:
            model_name: Name of T5 model
            device: Device to use (cuda or cpu)
            use_cache: Whether to use explanation caching
            cache_size: Maximum cache size
        """
        self.model = T5ErrorExplainer(model_name, device)
        self.device = device
        self.use_cache = use_cache
        
        if use_cache:
            self.cache = ExplanationCache(cache_size)
        else:
            self.cache = None
        
        self.stats = {
            'total_explanations': 0,
            'cache_hits': 0,
            'generation_time': 0,
            'errors_processed': 0
        }
    
    def explain_error(
        self,
        error_message: str,
        code_context: str = "",
        language: str = "c",
        educational_level: str = "beginner"  # beginner, intermediate, advanced
    ) -> str:
        """
        Generate explanation for an error
        Args:
            error_message: The error message
            code_context: Code surrounding the error
            language: Programming language
            educational_level: Target education level
        Returns:
            Educational explanation
        """
        try:
            cache_key = f"{language}:{error_message}:{educational_level}"
            # Check cache
            if self.use_cache and self.cache:
                cached = self.cache.get(cache_key)
                if cached:
                    self.stats['cache_hits'] += 1
                    return cached
            # Prepare prompt
            prompt = f"explain error for {educational_level}: {error_message}"
            if code_context:
                prompt += f" code: {code_context[:100]}"
            # Generate explanation
            start_time = time.time()
            explanation = self.model.generate_explanation(
                error_message,
                code_context,
                max_length=256 if educational_level == "beginner" else 300,
                num_beams=4
            )
            generation_time = time.time() - start_time
            # Cache result
            if self.use_cache and self.cache:
                self.cache.put(cache_key, explanation)
            # Update statistics
            self.stats['total_explanations'] += 1
            self.stats['generation_time'] += generation_time
            return explanation
        except Exception as e:
            # Generate user-friendly explanation for internal errors
            return f"An internal error occurred while generating the explanation: {str(e)}. This may be due to a bug or missing variable. Please check your code and try again."
    
    def explain_error(
        self,
        error_message: str,
        code_context: str = "",
        language: str = "c",
        educational_level: str = None,
        user_profile: dict = None
    ) -> str:
        """
        Explain error with personalized adaptation.
        Args:
            error_message: The error message to explain
            code_context: Optional code context
            language: Programming language
            educational_level: User's experience level
            user_profile: Optional dict with user preferences
        Returns:
            Personalized explanation string
        """
        # Determine level
        if educational_level is None and user_profile:
            educational_level = user_profile.get("level", "beginner")
        elif educational_level is None:
            educational_level = "beginner"

        # Personalize explanation style
        style = user_profile.get("style", "default") if user_profile else "default"
        add_examples = user_profile.get("examples", True) if user_profile else True

        # Generate explanation
        start_time = time.time()
        explanation = self.model.generate_explanation(
            error_message,
            code_context,
            max_length=256 if educational_level == "beginner" else 300,
            num_beams=4
        )
        generation_time = time.time() - start_time

        # Post-process for level
        if educational_level == "beginner":
            explanation = self.simplify_explanation(explanation)
            if add_examples:
                explanation += "\nExample: See how to fix this below."
        elif educational_level == "intermediate":
            explanation += "\nTip: Review related concepts for deeper understanding."
        elif educational_level == "advanced":
            explanation += "\nAdvanced Note: See compiler documentation for more details."

        # Style adaptation (future extension)
        if style == "friendly":
            explanation = "Hey there! " + explanation
        elif style == "formal":
            explanation = "Explanation: " + explanation

        # Cache result
        if self.use_cache and self.cache:
            cache_key = f"{language}:{error_message}:{educational_level}"
            self.cache.put(cache_key, explanation)

        # Update statistics
        self.stats['total_explanations'] += 1
        self.stats['generation_time'] += generation_time

        return explanation

    def simplify_explanation(self, explanation: str) -> str:
        """Simplify explanation for beginners."""
        # Use DataPreprocessor if available
        try:
            from src.dataset import DataPreprocessor
            return DataPreprocessor.simplify_explanation_for_beginners(explanation)
        except Exception:
            return explanation
        # Generate explanation
        explanation = self.explain_error(
            diagnostic.message,
            context_str,
            diagnostic.file.split('.')[-1],
            educational_level
        )
        
        # Check security
        is_safe, safety_reason = SecurityGuard.is_safe(diagnostic.message, diagnostic.file.split('.')[-1])
        
        result = {
            'error_type': diagnostic.error_type,
            'original_message': diagnostic.message,
            'explanation': explanation,
            'file': diagnostic.file,
            'line': diagnostic.line,
            'column': diagnostic.column,
            'context': context.to_dict() if context else None,
            'is_secure': is_safe,
            'security_note': safety_reason if not is_safe else None,
            'timestamp': datetime.now().isoformat()
        }
        
        self.stats['errors_processed'] += 1
        
        return result
    
    def batch_explain(
        self,
        errors: List[Tuple[str, str]],  # (message, context) tuples
        language: str = "c",
        educational_level: str = "beginner"
    ) -> List[str]:
        """
        Explain multiple errors
        
        Args:
            errors: List of (message, context) tuples
            language: Programming language
            educational_level: Target education level
        
        Returns:
            List of explanations
        """
        explanations = []
        
        for error_msg, context in errors:
            explanation = self.explain_error(
                error_msg,
                context,
                language,
                educational_level
            )
            explanations.append(explanation)
        
        return explanations
    
    def get_statistics(self) -> Dict:
        """Get tutor statistics"""
        stats = self.stats.copy()
        
        if self.cache:
            stats['cache_stats'] = self.cache.stats()
        
        if stats['total_explanations'] > 0:
            stats['avg_generation_time'] = stats['generation_time'] / stats['total_explanations']
        
        return stats
    
    def reset_statistics(self):
        """Reset statistics"""
        self.stats = {
            'total_explanations': 0,
            'cache_hits': 0,
            'generation_time': 0,
            'errors_processed': 0
        }
    
    def clear_cache(self):
        """Clear explanation cache"""
        if self.cache:
            self.cache.clear()
