"""Configuration module for Error Explanation System"""

import yaml
from pathlib import Path
from dataclasses import dataclass
from typing import Optional


@dataclass
class TrainingConfig:
    """Training hyperparameters configuration"""
    learning_rate: float = 1e-4
    batch_size: int = 8
    num_epochs: int = 3
    warmup_steps: int = 500
    max_seq_length: int = 512
    max_target_length: int = 256
    weight_decay: float = 0.01
    num_workers: int = 4
    gradient_accumulation_steps: int = 1
    device: str = "cuda"  # or "cpu"
    seed: int = 42


@dataclass
class ModelConfig:
    """Model configuration"""
    model_name: str = "t5-base"
    model_size: str = "base"  # base, small, large
    pretrained_checkpoint: Optional[str] = None
    max_length: int = 512
    output_length: int = 256
    num_beams: int = 4
    early_stopping: bool = True


@dataclass
class DataConfig:
    """Data configuration"""
    data_dir: str = "datasets"
    train_split: float = 0.7
    val_split: float = 0.15
    test_split: float = 0.15
    random_seed: int = 42
    stratify_by_error_type: bool = True


class Config:
    """Main configuration loader"""
    
    @staticmethod
    def load_from_yaml(path: str) -> TrainingConfig:
        """Load training config from YAML file"""
        with open(path, 'r') as f:
            config_dict = yaml.safe_load(f)
        return TrainingConfig(**config_dict)
    
    @staticmethod
    def get_default_training_config() -> TrainingConfig:
        """Get default training configuration"""
        return TrainingConfig()
    
    @staticmethod
    def get_default_model_config() -> ModelConfig:
        """Get default model configuration"""
        return ModelConfig()
    
    @staticmethod
    def get_default_data_config() -> DataConfig:
        """Get default data configuration"""
        return DataConfig()
