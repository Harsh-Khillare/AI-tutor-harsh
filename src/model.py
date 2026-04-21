"""T5 Model Module"""

import torch
import torch.nn as nn
from transformers import T5ForConditionalGeneration, T5Tokenizer
from typing import Dict, Optional, Tuple
import os


class T5ErrorExplainer:
    """T5-based model for error explanation"""
    
    def __init__(self, model_name: str = "t5-base", device: str = "cuda" if torch.cuda.is_available() else "cpu"):
        """
        Initialize T5 model
        
        Args:
            model_name: Name of T5 model (t5-small, t5-base, t5-large)
            device: Device to load model on (cuda or cpu)
        """
        self.device = device
        self.model_name = model_name
        
        # Load tokenizer
        self.tokenizer = T5Tokenizer.from_pretrained(model_name)
        
        # Load model
        self.model = T5ForConditionalGeneration.from_pretrained(model_name)
        self.model.to(device)
        self.model.eval()
        
        # Suppress duplicate output - only log if needed for debugging
    
    def generate_explanation(
        self,
        error_message: str,
        code_context: str = "",
        max_length: int = 256,
        num_beams: int = 4,
        temperature: float = 0.7,
        top_p: float = 0.9
    ) -> str:
        """
        Generate explanation for an error
        
        Args:
            error_message: The error message to explain
            code_context: Optional code context
            max_length: Maximum length of explanation
            num_beams: Number of beams for beam search
            temperature: Sampling temperature
            top_p: Top-p (nucleus) sampling parameter
        
        Returns:
            Generated explanation
        """
        # Prepare input
        if code_context:
            input_text = f"explain error: {error_message} code: {code_context[:200]}"
        else:
            input_text = f"explain error: {error_message}"
        
        # Tokenize
        input_ids = self.tokenizer.encode(input_text, return_tensors="pt").to(self.device)
        
        # Generate
        with torch.no_grad():
            output_ids = self.model.generate(
                input_ids,
                max_length=max_length,
                num_beams=num_beams,
                temperature=temperature,
                top_p=top_p,
                early_stopping=True,
                do_sample=True
            )
        
        # Decode
        explanation = self.tokenizer.decode(output_ids[0], skip_special_tokens=True)
        
        return explanation
    
    def batch_generate(
        self,
        error_messages: list,
        code_contexts: Optional[list] = None,
        batch_size: int = 8,
        max_length: int = 256
    ) -> list:
        """
        Generate explanations for multiple errors
        
        Args:
            error_messages: List of error messages
            code_contexts: Optional list of code contexts
            batch_size: Batch size for processing
            max_length: Maximum length of explanations
        
        Returns:
            List of explanations
        """
        explanations = []
        
        for i in range(0, len(error_messages), batch_size):
            batch_errors = error_messages[i:i+batch_size]
            batch_contexts = code_contexts[i:i+batch_size] if code_contexts else [None] * len(batch_errors)
            
            batch_explanations = []
            
            for error, context in zip(batch_errors, batch_contexts):
                explanation = self.generate_explanation(error, context or "", max_length)
                batch_explanations.append(explanation)
            
            explanations.extend(batch_explanations)
        
        return explanations
    
    def save_model(self, save_dir: str):
        """Save model and tokenizer"""
        os.makedirs(save_dir, exist_ok=True)
        self.model.save_pretrained(save_dir)
        self.tokenizer.save_pretrained(save_dir)
        print(f"Model saved to {save_dir}")
    
    def load_model(self, model_dir: str):
        """Load fine-tuned model"""
        self.model = T5ForConditionalGeneration.from_pretrained(model_dir)
        self.tokenizer = T5Tokenizer.from_pretrained(model_dir)
        self.model.to(self.device)
        self.model.eval()
        print(f"Model loaded from {model_dir}")
    
    def to_device(self, tensor):
        """Move tensor to device"""
        return tensor.to(self.device)
    
    def get_model_size(self) -> float:
        """Get model size in MB"""
        total_params = sum(p.numel() for p in self.model.parameters())
        size_mb = total_params * 4 / (1024 ** 2)  # Assuming float32
        return size_mb
    
    def enable_gradient_checkpointing(self):
        """Enable gradient checkpointing to save memory"""
        self.model.gradient_checkpointing_enable()
    
    def train_mode(self):
        """Set model to training mode"""
        self.model.train()
    
    def eval_mode(self):
        """Set model to evaluation mode"""
        self.model.eval()
