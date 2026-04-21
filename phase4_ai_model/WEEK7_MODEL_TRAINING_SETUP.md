# Week 7: AI Model Selection & Training Setup

## Part 1: Model Architecture & Design

### 1.1 Selected Architecture: Fine-tuned T5

**Why T5?**
- ✅ Pre-trained on 750GB of text (C4 dataset)
- ✅ Designed for text-to-text tasks
- ✅ Can be fine-tuned on modest datasets (100-1000 examples works)
- ✅ Multiple sizes available (small to large)
- ✅ Open-source, easy to deploy

**Model Variants:**
```
T5 Model Sizes:
├─ t5-small      (60M parameters)  - Fast, good for MVP
├─ t5-base       (220M parameters) - Balanced, recommended
├─ t5-large      (770M parameters) - Best quality, slower
└─ t5-3b         (3B parameters)  - Excellent, needs GPU
```

**Selected: t5-base** (good balance of quality and speed)

---

### 1.2 Model Architecture Diagram

```
T5 ARCHITECTURE FOR ERROR EXPLANATION
═════════════════════════════════════════════════════════════

INPUT:
┌───────────────────────────────────────────────────────────┐
│ explain: error: 'x' undeclared (first use in this function)│
│ context: int main() { printf("%d", x); return 0; }        │
└───────────────────────────────────────────────────────────┘
                        ↓
        [TOKENIZATION & EMBEDDING]
                        ↓
   ┌──────────────────────────────────────┐
   │ Token IDs: [2, 33, 100, 45, ...]     │
   │ Embeddings: [embedding vectors]      │
   │ Attention Mask: [1, 1, 1, ...]       │
   └──────────────────────────────────────┘

                        ↓

    ╔════════════════════════════════════╗
    ║  ENCODER (12 Transformer Blocks)   ║
    ║                                    ║
    ║  ┌──────────────────────────────┐  ║
    ║  │ Multi-Head Self-Attention    │  ║
    ║  │ (Each token attends to all)  │  ║
    ║  └──────────────────────────────┘  ║
    ║                ↓                   ║
    ║  ┌──────────────────────────────┐  ║
    ║  │ Feed-Forward Network         │  ║
    ║  │ (Linear → ReLU → Linear)     │  ║
    ║  └──────────────────────────────┘  ║
    ║                ↓                   ║
    ║  [Repeat 12 times]                 ║
    ║                                    ║
    ║  Output: Contextualized embeddings │
    ║          for each input token      │
    ╚════════════════════════════════════╝

                        ↓

        Context Vector (decoder input)

                        ↓

    ╔════════════════════════════════════╗
    ║  DECODER (12 Transformer Blocks)   ║
    ║  + Cross-Attention to Encoder      ║
    ║                                    ║
    ║  Generates output tokens one-by-one
    ║                                    ║
    ║  START TOKEN: <sos>                ║
    ║       ↓                            ║
    ║   "You" (token 1)                  ║
    ║       ↓                            ║
    ║   "used" (token 2)                 ║
    ║       ↓                            ║
    ║   "variable" (token 3)             ║
    ║       ↓                            ║
    ║   ... continue until <eos>         ║
    ╚════════════════════════════════════╝

                        ↓

OUTPUT:
┌───────────────────────────────────────────────────────────┐
│ You used variable 'x' without declaring it first. In C,    │
│ every variable must be declared with its type (int, char,  │
│ float, etc.) before you use it.                            │
│                                                            │
│ Add this line before using x:                              │
│ int x = 0;                                                 │
└───────────────────────────────────────────────────────────┘
```

---

### 1.3 Training Input/Output Format

```python
# Training Example
{
    "input": """explain: error: 'x' undeclared (first use in this function)
context: {
    "code": "int main() { printf(\"%d\", x); return 0; }",
    "error_line": "printf(\"%d\", x);",
    "line_number": 3
}""",
    
    "output": """You used variable 'x' without declaring it.
Variables must be declared before use.
Add: int x = 0;"""
}
```

---

## Part 2: Training Pipeline Setup

### 2.1 PyTorch Training Implementation

```python
# model_trainer.py

import torch
import json
import os
from torch.utils.data import Dataset, DataLoader
from transformers import T5Tokenizer, T5ForConditionalGeneration, Trainer, TrainingArguments
from torch.optim import AdamW
from tqdm import tqdm

class ErrorExplanationDataset(Dataset):
    """Custom dataset for error explanations"""
    
    def __init__(self, json_file: str, tokenizer, max_input_length: int = 512, 
                 max_output_length: int = 256):
        with open(json_file, 'r') as f:
            self.errors = json.load(f)
        
        self.tokenizer = tokenizer
        self.max_input_length = max_input_length
        self.max_output_length = max_output_length
    
    def __len__(self):
        return len(self.errors)
    
    def __getitem__(self, idx):
        error = self.errors[idx]
        
        # Construct input
        error_msg = error["original_error"]["error_message"]
        code_context = error["source_code"]["full_code"][:200]  # Truncate long code
        
        input_text = f"""explain: {error_msg}
context: {code_context}"""
        
        # Output: explanation
        explanation = error.get("explanation", {})
        output_text = f"""{explanation.get('what', '')}
{explanation.get('why', '')}
{explanation.get('how', '')}"""
        
        # Tokenize
        input_encoding = self.tokenizer(
            input_text,
            max_length=self.max_input_length,
            padding='max_length',
            truncation=True,
            return_tensors="pt"
        )
        
        output_encoding = self.tokenizer(
            output_text,
            max_length=self.max_output_length,
            padding='max_length',
            truncation=True,
            return_tensors="pt"
        )
        
        labels = output_encoding['input_ids'].clone()
        labels[labels == self.tokenizer.pad_token_id] = -100  # Ignore pad tokens in loss
        
        return {
            'input_ids': input_encoding['input_ids'].flatten(),
            'attention_mask': input_encoding['attention_mask'].flatten(),
            'labels': labels.flatten()
        }


class ErrorExplanationTrainer:
    """Train T5 model on error explanations"""
    
    def __init__(self, model_name: str = "t5-base"):
        self.model_name = model_name
        self.tokenizer = T5Tokenizer.from_pretrained(model_name)
        self.model = T5ForConditionalGeneration.from_pretrained(model_name)
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(self.device)
    
    def setup_training_data(self, train_file: str, val_file: str, 
                           batch_size: int = 8):
        """Prepare training and validation data"""
        
        train_dataset = ErrorExplanationDataset(train_file, self.tokenizer)
        val_dataset = ErrorExplanationDataset(val_file, self.tokenizer)
        
        self.train_loader = DataLoader(train_dataset, batch_size=batch_size, 
                                       shuffle=True)
        self.val_loader = DataLoader(val_dataset, batch_size=batch_size)
        
        print(f"Training set: {len(train_dataset)} examples")
        print(f"Validation set: {len(val_dataset)} examples")
    
    def train(self, num_epochs: int = 3, learning_rate: float = 1e-4, 
              output_dir: str = "models/t5_finetuned"):
        """Train model"""
        
        optimizer = AdamW(self.model.parameters(), lr=learning_rate)
        
        os.makedirs(output_dir, exist_ok=True)
        
        for epoch in range(num_epochs):
            print(f"\n=== Epoch {epoch + 1}/{num_epochs} ===")
            
            # Training
            self.model.train()
            total_train_loss = 0
            
            for batch in tqdm(self.train_loader, desc="Training"):
                input_ids = batch['input_ids'].to(self.device)
                attention_mask = batch['attention_mask'].to(self.device)
                labels = batch['labels'].to(self.device)
                
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels
                )
                
                loss = outputs.loss
                total_train_loss += loss.item()
                
                loss.backward()
                optimizer.step()
                optimizer.zero_grad()
            
            avg_train_loss = total_train_loss / len(self.train_loader)
            print(f"Average Training Loss: {avg_train_loss:.4f}")
            
            # Validation
            val_loss = self.evaluate()
            print(f"Validation Loss: {val_loss:.4f}")
            
            # Save checkpoint
            checkpoint_dir = f"{output_dir}/checkpoint_epoch_{epoch+1}"
            os.makedirs(checkpoint_dir, exist_ok=True)
            self.model.save_pretrained(checkpoint_dir)
            self.tokenizer.save_pretrained(checkpoint_dir)
            print(f"Checkpoint saved to {checkpoint_dir}")
        
        # Save final model
        self.model.save_pretrained(output_dir)
        self.tokenizer.save_pretrained(output_dir)
        print(f"\nFinal model saved to {output_dir}")
    
    def evaluate(self) -> float:
        """Evaluate on validation set"""
        self.model.eval()
        total_val_loss = 0
        
        with torch.no_grad():
            for batch in tqdm(self.val_loader, desc="Validating"):
                input_ids = batch['input_ids'].to(self.device)
                attention_mask = batch['attention_mask'].to(self.device)
                labels = batch['labels'].to(self.device)
                
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels
                )
                
                loss = outputs.loss
                total_val_loss += loss.item()
        
        return total_val_loss / len(self.val_loader)
    
    def generate_explanation(self, error_msg: str, code_context: str,
                            max_length: int = 200) -> str:
        """Generate explanation for a new error"""
        
        input_text = f"""explain: {error_msg}
context: {code_context}"""
        
        input_ids = self.tokenizer.encode(input_text, return_tensors="pt").to(self.device)
        
        output_ids = self.model.generate(
            input_ids,
            max_length=max_length,
            num_beams=4,
            early_stopping=True
        )
        
        explanation = self.tokenizer.decode(output_ids[0], skip_special_tokens=True)
        return explanation

```

---

### 2.2 Training Configuration

```yaml
# training_config.yaml

model:
  name: "t5-base"
  from_pretrained: true
  
training:
  learning_rate: 1.0e-4
  batch_size: 8
  num_epochs: 3
  max_steps: -1  # Use num_epochs instead
  warmup_steps: 500
  weight_decay: 0.01
  
data:
  train_file: "datasets/splits/train.json"
  val_file: "datasets/splits/val.json"
  test_file: "datasets/splits/test.json"
  
  max_input_length: 512
  max_output_length: 256
  
  pad_token_id: 0
  
device:
  use_cuda: true
  num_workers: 4
  
checkpointing:
  save_strategy: "epoch"
  save_total_limit: 3
  
evaluation:
  eval_strategy: "epoch"
  metric_for_best_model: "eval_loss"
  
output:
  output_dir: "models/t5_finetuned"
  overwrite_output_dir: true
  logging_dir: "logs"
  logging_steps: 10
```

---

### 2.3 Training Script

```python
# train.py

from model_trainer import ErrorExplanationTrainer
import yaml

def main():
    # Load config
    with open("training_config.yaml", "r") as f:
        config = yaml.safe_load(f)
    
    # Initialize trainer
    trainer = ErrorExplanationTrainer(model_name=config["model"]["name"])
    
    # Setup data
    trainer.setup_training_data(
        train_file=config["data"]["train_file"],
        val_file=config["data"]["val_file"],
        batch_size=config["training"]["batch_size"]
    )
    
    # Train
    trainer.train(
        num_epochs=config["training"]["num_epochs"],
        learning_rate=config["training"]["learning_rate"],
        output_dir=config["output"]["output_dir"]
    )
    
    print("\n✓ Training complete!")
    print(f"Model saved to: {config['output']['output_dir']}")

if __name__ == "__main__":
    main()
```

---

## Part 3: Model Evaluation Setup

### 3.1 Evaluation Metrics

```python
# evaluation_metrics.py

from nltk.translate.bleu_score import sentence_bleu
from nltk.tokenize import word_tokenize
import statistics

class EvaluationMetrics:
    """Calculate evaluation metrics"""
    
    @staticmethod
    def bleu_score(reference: str, hypothesis: str) -> float:
        """Calculate BLEU score (0-1)"""
        reference_tokens = word_tokenize(reference.lower())
        hypothesis_tokens = word_tokenize(hypothesis.lower())
        
        score = sentence_bleu([reference_tokens], hypothesis_tokens, 
                             weights=(0.25, 0.25, 0.25, 0.25))
        return score
    
    @staticmethod
    def rouge_score(reference: str, hypothesis: str) -> Dict[str, float]:
        """Calculate ROUGE score"""
        from rouge_score import rouge_scorer
        
        scorer = rouge_scorer.RougeScorer(['rouge1', 'rougeL'], use_stemmer=True)
        scores = scorer.score(reference, hypothesis)
        
        return {
            "rouge1": scores['rouge1'].fmeasure,
            "rougeL": scores['rougeL'].fmeasure
        }
    
    @staticmethod
    def semantic_similarity(reference: str, hypothesis: str) -> float:
        """Calculate semantic similarity using embeddings"""
        from sentence_transformers import SentenceTransformer, util
        
        model = SentenceTransformer('all-MiniLM-L6-v2')
        
        emb_ref = model.encode(reference, convert_to_tensor=True)
        emb_hyp = model.encode(hypothesis, convert_to_tensor=True)
        
        similarity = util.pytorch_cos_sim(emb_ref, emb_hyp)[0][0].item()
        return similarity
    
    @staticmethod
    def evaluate_batch(predictions: List[str], 
                      references: List[str]) -> Dict[str, float]:
        """Evaluate entire batch"""
        
        bleu_scores = []
        rouge_scores = {'rouge1': [], 'rougeL': []}
        semantic_sims = []
        
        for pred, ref in zip(predictions, references):
            bleu_scores.append(EvaluationMetrics.bleu_score(ref, pred))
            rouge = EvaluationMetrics.rouge_score(ref, pred)
            rouge_scores['rouge1'].append(rouge['rouge1'])
            rouge_scores['rougeL'].append(rouge['rougeL'])
            semantic_sims.append(EvaluationMetrics.semantic_similarity(ref, pred))
        
        return {
            "bleu_avg": statistics.mean(bleu_scores),
            "bleu_std": statistics.stdev(bleu_scores) if len(bleu_scores) > 1 else 0,
            "rouge1_avg": statistics.mean(rouge_scores['rouge1']),
            "rougeL_avg": statistics.mean(rouge_scores['rougeL']),
            "semantic_similarity_avg": statistics.mean(semantic_sims)
        }

```

---

## Part 4: Setup Script

```bash
# setup_training.sh

#!/bin/bash

echo "Setting up training environment..."

# Create directories
mkdir -p models logs datasets checkpoints

# Install dependencies
pip install torch==2.0.0
pip install transformers==4.30.0
pip install datasets
pip install pytorch-lightning
pip install nltk
pip install rouge-score
pip install sentence-transformers
pip install tqdm
pip install pyyaml

echo "✓ Training environment ready!"
echo "Run 'python train.py' to start training"
```

---

## Conclusion for Week 7

✅ T5 model architecture selected and explained  
✅ Training pipeline implemented with PyTorch  
✅ Dataset classes created  
✅ Training configuration defined  
✅ Evaluation metrics configured  
✅ Training script ready to execute  

Next: Week 8 will execute training and evaluate results
