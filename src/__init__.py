"""AI Error Tutor - Educational compiler error explanation system"""

__version__ = "1.0.0"
__author__ = "AI Error Tutor Team"

from .config import TrainingConfig, ModelConfig, DataConfig, Config
from .error_generator import ErrorDataset, CErrorGenerator, PythonErrorGenerator, CompilerError
from .error_context import ContextExtractor, ErrorContext
from .dataset import DataProcessor, ErrorExplanationDataset, DataPreprocessor
from .model import T5ErrorExplainer
from .trainer import ErrorExplanationTrainer
from .ai_tutor import AITutor
from .error_collector import CompilerErrorCollector, CompilerDiagnostic
from .security_guard import SecurityGuard
from .cli import cli

__all__ = [
    'TrainingConfig',
    'ModelConfig', 
    'DataConfig',
    'Config',
    'ErrorDataset',
    'CErrorGenerator',
    'PythonErrorGenerator',
    'CompilerError',
    'ContextExtractor',
    'ErrorContext',
    'DataProcessor',
    'ErrorExplanationDataset',
    'DataPreprocessor',
    'T5ErrorExplainer',
    'ErrorExplanationTrainer',
    'AITutor',
    'CompilerErrorCollector',
    'CompilerDiagnostic',
    'SecurityGuard',
    'cli',
]
