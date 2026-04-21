"""Dataset Module for Model Training"""

import json
import os
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from sklearn.model_selection import train_test_split
import torch
from torch.utils.data import Dataset
import numpy as np


@dataclass
class DataPoint:
    """Single training data point"""
    input_text: str
    target_text: str
    error_type: str
    language: str


class ErrorExplanationDataset(Dataset):
    """PyTorch Dataset for error explanations"""
    
    def __init__(self, data_points: List[DataPoint], tokenizer, max_input_length: int = 512, max_target_length: int = 256):
        """
        Initialize dataset
        
        Args:
            data_points: List of DataPoint objects
            tokenizer: Hugging Face tokenizer
            max_input_length: Max input sequence length
            max_target_length: Max target sequence length
        """
        self.data_points = data_points
        self.tokenizer = tokenizer
        self.max_input_length = max_input_length
        self.max_target_length = max_target_length
    
    def __len__(self) -> int:
        return len(self.data_points)
    
    def __getitem__(self, idx: int) -> Dict:
        """Get single data point"""
        data = self.data_points[idx]
        
        # Encode input
        inputs = self.tokenizer(
            data.input_text,
            max_length=self.max_input_length,
            truncation=True,
            padding='max_length',
            return_tensors='pt'
        )
        
        # Encode target
        targets = self.tokenizer(
            data.target_text,
            max_length=self.max_target_length,
            truncation=True,
            padding='max_length',
            return_tensors='pt'
        )
        
        return {
            'input_ids': inputs['input_ids'].squeeze(),
            'attention_mask': inputs['attention_mask'].squeeze(),
            'labels': targets['input_ids'].squeeze(),
            'decoder_attention_mask': targets['attention_mask'].squeeze(),
            'error_type': data.error_type,
            'language': data.language
        }


class DataProcessor:
    """Process raw error data into training data"""
    
    @staticmethod
    def load_errors_from_json(filepath: str) -> List[Dict]:
        """Load errors from JSON file"""
        with open(filepath, 'r') as f:
            return json.load(f)
    
    @staticmethod
    def create_data_points(errors: List[Dict], use_context: bool = True) -> List[DataPoint]:
        """
        Create DataPoint objects from raw errors
        
        Args:
            errors: List of error dictionaries
            use_context: Whether to include code context in input
        
        Returns:
            List of DataPoint objects
        """
        data_points = []
        
        for error in errors:
            if use_context:
                input_text = f"Error: {error['original_message']} | Code: {error['code_snippet'][:200]}"
            else:
                input_text = error['original_message']
            
            target_text = error.get('explanation', 'No explanation available')
            
            data_point = DataPoint(
                input_text=input_text,
                target_text=target_text,
                error_type=error.get('error_type', 'unknown'),
                language=error.get('language', 'unknown')
            )
            data_points.append(data_point)
        
        return data_points
    
    @staticmethod
    def split_dataset(
        data_points: List[DataPoint],
        train_ratio: float = 0.7,
        val_ratio: float = 0.15,
        test_ratio: float = 0.15,
        stratify_by_error_type: bool = True,
        random_seed: int = 42
    ) -> Tuple[List[DataPoint], List[DataPoint], List[DataPoint]]:
        """
        Split dataset into train/val/test
        
        Args:
            data_points: List of data points
            train_ratio: Training set ratio
            val_ratio: Validation set ratio
            test_ratio: Test set ratio
            stratify_by_error_type: Stratify split by error type
            random_seed: Random seed for reproducibility
        
        Returns:
            Tuple of (train, val, test) data points
        """
        # Verify ratios sum to 1
        assert abs(train_ratio + val_ratio + test_ratio - 1.0) < 1e-6, "Ratios must sum to 1"
        
        stratify_labels = None
        if stratify_by_error_type:
            # Get stratification labels
            stratify_labels = [dp.error_type for dp in data_points]
            
            # Check if stratification is viable (need at least 2 samples per class)
            from collections import Counter
            label_counts = Counter(stratify_labels)
            min_count = min(label_counts.values())
            if min_count < 2:
                # Can't stratify with classes that have < 2 samples
                print(f"⚠ Warning: Stratification disabled (some classes have < 2 samples: {dict(label_counts)})")
                stratify_labels = None
        
        # Split into train and temp
        train, temp = train_test_split(
            data_points,
            train_size=train_ratio,
            random_state=random_seed,
            stratify=stratify_labels
        )
        
        # Split temp into val and test
        val_ratio_adjusted = val_ratio / (val_ratio + test_ratio)
        temp_labels = None
        if stratify_by_error_type:
            temp_labels = [dp.error_type for dp in temp]
            
            # Check if stratification is viable for this split
            from collections import Counter
            label_counts = Counter(temp_labels)
            min_count = min(label_counts.values()) if label_counts else 0
            if min_count < 2:
                temp_labels = None
        
        val, test = train_test_split(
            temp,
            train_size=val_ratio_adjusted,
            random_state=random_seed,
            stratify=temp_labels
        )
        
        return train, val, test
    
    @staticmethod
    def create_data_loader(
        data_points: List[DataPoint],
        tokenizer,
        batch_size: int = 8,
        shuffle: bool = True,
        num_workers: int = 0,
        max_input_length: int = 512,
        max_target_length: int = 256
    ):
        """
        Create PyTorch DataLoader
        
        Args:
            data_points: List of data points
            tokenizer: Hugging Face tokenizer
            batch_size: Batch size
            shuffle: Whether to shuffle data
            num_workers: Number of workers
            max_input_length: Max input length
            max_target_length: Max target length
        
        Returns:
            PyTorch DataLoader
        """
        from torch.utils.data import DataLoader
        
        dataset = ErrorExplanationDataset(
            data_points,
            tokenizer,
            max_input_length,
            max_target_length
        )
        
        return DataLoader(
            dataset,
            batch_size=batch_size,
            shuffle=shuffle,
            num_workers=num_workers
        )


class DataPreprocessor:
    """Text preprocessing for error messages"""
    
    # Jargon simplification dictionary
    JARGON_MAPPING = {
        "undefined reference": "not found",
        "implicit declaration": "not announced before use",
        "incompatible types": "wrong type",
        "expected declaration": "missing or wrong syntax",
        "does not name a type": "is not a type",
        "no match for operator": "cannot use this operation",
        "no suitable method": "no matching function",
        "out of range": "value too large or too small",
        "buffer overflow": "writing too much data",
        "segmentation fault": "accessing invalid memory",
    }
    
    @staticmethod
    def normalize_error_message(message: str) -> str:
        """Normalize error message"""
        # Convert to lowercase
        message = message.lower()
        
        # Apply jargon simplification
        for technical, simple in DataPreprocessor.JARGON_MAPPING.items():
            message = message.replace(technical.lower(), simple.lower())
        
        # Remove extra whitespace
        message = ' '.join(message.split())
        
        return message
    
    @staticmethod
    def preprocess_explanation(explanation: str) -> str:
        """Preprocess explanation text"""
        # Remove extra newlines
        explanation = '\n'.join(line.strip() for line in explanation.split('\n') if line.strip())
        
        # Remove extra whitespace
        explanation = ' '.join(explanation.split())
        
        return explanation
    
    @staticmethod
    def simplify_explanation_for_beginners(explanation: str) -> str:
        """Simplify explanation for beginner level"""
        # Replace technical terms with simpler ones
        replacements = {
            "uninitialized variable": "variable that wasn't given an initial value",
            "segmentation fault": "memory error",
            "dangling pointer": "pointer to deleted memory",
            "null pointer dereference": "accessing a pointer that points to nothing",
            "buffer overflow": "writing too much data into a fixed-size container",
        }
        
        for technical, simple in replacements.items():
            explanation = explanation.replace(technical, simple)
        
        return explanation
