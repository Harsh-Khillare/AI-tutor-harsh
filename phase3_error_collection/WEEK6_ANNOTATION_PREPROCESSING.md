# Week 6: Error Annotation & Preprocessing

## Part 1: Error Annotation Framework

### 1.1 Annotation Template Creation

```json
{
  "ANNOTATION_TEMPLATE": {
    "error_id": "c_0001_undefined_variable",
    
    "STEP 1: Explanation Generation": {
      "what_statement": "REQUIRED - What is the error? 1-2 sentences.",
      "why_statement": "REQUIRED - Why is this an error? Explain the concept.",
      "how_statement": "REQUIRED - How to fix? Provide concrete steps.",
      "educational_note": "OPTIONAL - Learning context or deeper explanation"
    },
    
    "STEP 2: Fix Suggestions": {
      "fix_1": {
        "description": "Brief description of fix",
        "corrected_code": "Full corrected code snippet",
        "explanation": "Why this fix works",
        "probability": 0.95,
        "likely_to_work": true
      },
      "fix_2": {
        "description": "Alternative fix",
        "corrected_code": "...",
        "explanation": "...",
        "probability": 0.60,
        "likely_to_work": true
      }
    },
    
    "STEP 3: Context Extraction": {
      "scope_variables": ["List of variables in scope"],
      "scope_functions": ["List of functions available"],
      "available_types": ["int", "char", "float"],
      "code_context_before": "Code before error line",
      "code_context_after": "Code after error line"
    },
    
    "STEP 4: Quality Assurance": {
      "explanation_clarity": "1-5 rating",
      "fix_correctness": "1-5 rating",
      "example_quality": "1-5 rating",
      "verified_by": "Instructor/Reviewer name",
      "verified_date": "YYYY-MM-DD"
    }
  }
}
```

### 1.2 Python Annotation Assistant

```python
# annotation_assistant.py

import json
from typing import Dict, List
from dataclasses import asdict

class AnnotationAssistant:
    """Help humans annotate errors with explanations"""
    
    def __init__(self):
        self.annotations = {}
        self.quality_stats = {
            "total_annotated": 0,
            "verified": 0,
            "pending_review": 0
        }
    
    def create_annotation(self, error_data: Dict) -> Dict:
        """Create annotation skeleton for human reviewer"""
        annotation = {
            "error_id": error_data["id"],
            "language": error_data["language"],
            "error_type": error_data["error_type"],
            
            # Auto-filled (human will review/edit)
            "what_statement": self._generate_initial_what(error_data),
            "why_statement": "",  # Require human input
            "how_statement": "",  # Require human input
            "educational_note": "",  # Optional
            
            # Fix suggestions
            "suggested_fixes": self._generate_initial_fixes(error_data),
            
            # Context
            "context": self._extract_context(error_data),
            
            # QA
            "status": "pending_annotation",
            "annotator": "unknown",
            "timestamp": ""
        }
        return annotation
    
    def _generate_initial_what(self, error_data: Dict) -> str:
        """Generate initial 'what' statement based on error type"""
        error_msg = error_data["original_error"]["error_message"]
        error_type = error_data["error_type"]
        
        if error_type == "undefined_variable":
            # Extract variable name from error message
            import re
            match = re.search(r"'(\w+)'", error_msg)
            var_name = match.group(1) if match else "variable"
            return f"You used {var_name} without declaring it."
        
        elif error_type == "type_error":
            return f"Type mismatch: incompatible types in operation."
        
        elif error_type == "syntax_error":
            return f"Syntax error: invalid syntax in code."
        
        else:
            return f"Error: {error_type}"
    
    def _generate_initial_fixes(self, error_data: Dict) -> List[Dict]:
        """Generate initial fix suggestions"""
        error_type = error_data["error_type"]
        
        if error_type == "undefined_variable":
            return [
                {
                    "id": 1,
                    "description": "Declare the variable",
                    "corrected_code": "(Human to fill in)",
                    "explanation": "Add a declaration line with appropriate type",
                    "probability": 0.9
                }
            ]
        
        return [{"id": 1, "description": "TBD", "corrected_code": "TBD", 
                 "explanation": "TBD", "probability": 0.5}]
    
    def _extract_context(self, error_data: Dict) -> Dict:
        """Extract code context around error"""
        lines = error_data["source_code"]["lines"]
        error_line = error_data["source_code"]["error_line"]
        
        start = max(0, error_line - 3)
        end = min(len(lines), error_line + 3)
        
        return {
            "error_line_num": error_line,
            "error_line_code": lines[error_line - 1] if error_line <= len(lines) else "",
            "context_before": "\n".join(lines[start:error_line-1]),
            "context_after": "\n".join(lines[error_line:end]),
            "full_file_lines": len(lines)
        }
    
    def save_annotation(self, annotation: Dict, output_file: str):
        """Save annotation to file"""
        with open(output_file, 'w') as f:
            json.dump(annotation, f, indent=2)
    
    def load_annotations(self, input_file: str) -> List[Dict]:
        """Load all annotations"""
        with open(input_file, 'r') as f:
            return json.load(f)
    
    def generate_batch_annotations(self, errors_file: str, 
                                   output_dir: str):
        """Generate annotation skeletons for batch"""
        with open(errors_file, 'r') as f:
            errors = json.load(f)
        
        for error in errors:
            annotation = self.create_annotation(error)
            output_file = f"{output_dir}/{error['id']}_annotation.json"
            self.save_annotation(annotation, output_file)
        
        print(f"Generated {len(errors)} annotation skeletons in {output_dir}")
```

---

## Part 2: Data Preprocessing Pipeline

### 2.1 Text Preprocessing

```python
# preprocessing.py

import re
import json
from typing import List, Dict

class TextPreprocessor:
    """Clean and normalize error messages and explanations"""
    
    @staticmethod
    def normalize_error_message(message: str) -> str:
        """Normalize compiler error message"""
        # Remove file paths (keep relative part)
        message = re.sub(r'^.*/', '', message)
        
        # Remove machine-specific info
        message = re.sub(r'0x[0-9a-f]+', '0x...', message)
        
        # Normalize whitespace
        message = ' '.join(message.split())
        
        # Remove trailing punctuation
        message = message.rstrip(':.;')
        
        return message
    
    @staticmethod
    def tokenize_explanation(text: str) -> List[str]:
        """Tokenize explanation text"""
        # Split on word boundaries
        tokens = re.findall(r'\b\w+\b|[.,!?;:]', text.lower())
        return tokens
    
    @staticmethod
    def extract_code_blocks(text: str) -> List[str]:
        """Extract code examples from explanation"""
        # Match code in backticks
        code_blocks = re.findall(r'`([^`]+)`', text)
        return code_blocks
    
    @staticmethod
    def remove_jargon(text: str, jargon_dict: Dict[str, str]) -> str:
        """Replace technical jargon with simpler terms"""
        for jargon, simple in jargon_dict.items():
            text = re.sub(r'\b' + jargon + r'\b', simple, text, flags=re.IGNORECASE)
        return text
    
    @staticmethod
    def split_sentences(text: str) -> List[str]:
        """Split text into sentences"""
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]

class JargonDictionary:
    """Map technical terms to beginner-friendly alternatives"""
    
    MAPPINGS = {
        # C/General
        "declare": "create/define",
        "undeclared": "not created",
        "instantiate": "create",
        "implicit": "automatic/hidden",
        "explicit": "clear/visible",
        "semantics": "meaning",
        "syntax": "structure/format",
        "token": "piece of code",
        "operand": "value",
        "operator": "symbol like + or -",
        "precedence": "order of operations",
        "scope": "area where a variable exists",
        "literal": "actual value like 5 or 'hello'",
        "type system": "rules about what types of values work together",
        "inference": "figuring out automatically",
        "coercion": "forcing one type to another",
        "casting": "converting between types",
        "polymorphism": "having many forms",
        "inheritance": "passing properties from one class to another",
        "encapsulation": "hiding details inside a box",
        
        # Python-specific
        "indentation": "spacing at the start of lines",
        "traceback": "stack trace/error history",
        "exception": "error/problem",
        "iterable": "something you can loop through",
        "attribute": "property/characteristic",
        "method": "function",
        "module": "file/library of functions",
        "namespace": "area where names exist",
        "binding": "connecting a name to a value",
    }
    
    @staticmethod
    def simplify_text(text: str) -> str:
        """Apply jargon simplification"""
        for jargon, simple in JargonDictionary.MAPPINGS.items():
            text = re.sub(r'\b' + jargon + r'\b', simple, text, flags=re.IGNORECASE)
        return text

```

### 2.2 Dataset Normalization

```python
# dataset_normalizer.py

class DatasetNormalizer:
    """Normalize dataset for consistent training"""
    
    @staticmethod
    def normalize_dataset(input_file: str, output_file: str):
        """Normalize entire dataset"""
        with open(input_file, 'r') as f:
            errors = json.load(f)
        
        normalized = []
        for error in errors:
            norm_error = DatasetNormalizer.normalize_entry(error)
            normalized.append(norm_error)
        
        with open(output_file, 'w') as f:
            json.dump(normalized, f, indent=2)
        
        print(f"Normalized {len(normalized)} errors to {output_file}")
    
    @staticmethod
    def normalize_entry(error: Dict) -> Dict:
        """Normalize single error entry"""
        # Normalize error message
        if "original_error" in error:
            error["original_error"]["error_message"] = TextPreprocessor.normalize_error_message(
                error["original_error"]["error_message"]
            )
        
        # Normalize explanation (if exists)
        if "explanation" in error:
            exp = error["explanation"]
            if "what" in exp:
                exp["what"] = exp["what"].strip()
            if "why" in exp:
                exp["why"] = exp["why"].strip()
            if "how" in exp:
                exp["how"] = exp["how"].strip()
        
        # Normalize code formatting
        if "source_code" in error and "full_code" in error["source_code"]:
            error["source_code"]["full_code"] = TextPreprocessor.normalize_whitespace(
                error["source_code"]["full_code"]
            )
        
        return error
    
    @staticmethod
    def normalize_whitespace(code: str) -> str:
        """Normalize code whitespace (consistent indentation)"""
        lines = code.split('\n')
        normalized = []
        for line in lines:
            # Use 4 spaces for indentation
            indentation = len(line) - len(line.lstrip())
            normalized_indent = (indentation // 4) * 4  # Round down to multiple of 4
            normalized_line = ' ' * normalized_indent + line.lstrip()
            normalized.append(normalized_line)
        return '\n'.join(normalized)

```

### 2.3 Dataset Splitting

```python
# dataset_splitter.py

import random
from typing import Tuple, List

class DatasetSplitter:
    """Split dataset into train/val/test"""
    
    @staticmethod
    def split_dataset(input_file: str, 
                      output_dir: str,
                      train_ratio: float = 0.7,
                      val_ratio: float = 0.15,
                      test_ratio: float = 0.15,
                      seed: int = 42) -> Dict[str, int]:
        """Split dataset into train (70%), val (15%), test (15%)"""
        
        random.seed(seed)
        
        with open(input_file, 'r') as f:
            all_errors = json.load(f)
        
        # Shuffle
        random.shuffle(all_errors)
        
        # Calculate split points
        total = len(all_errors)
        train_end = int(total * train_ratio)
        val_end = train_end + int(total * val_ratio)
        
        # Split
        train_set = all_errors[:train_end]
        val_set = all_errors[train_end:val_end]
        test_set = all_errors[val_end:]
        
        # Save
        os.makedirs(output_dir, exist_ok=True)
        
        with open(f"{output_dir}/train.json", 'w') as f:
            json.dump(train_set, f, indent=2)
        
        with open(f"{output_dir}/val.json", 'w') as f:
            json.dump(val_set, f, indent=2)
        
        with open(f"{output_dir}/test.json", 'w') as f:
            json.dump(test_set, f, indent=2)
        
        print(f"Dataset split:")
        print(f"  Train: {len(train_set)} ({len(train_set)/total*100:.1f}%)")
        print(f"  Val:   {len(val_set)} ({len(val_set)/total*100:.1f}%)")
        print(f"  Test:  {len(test_set)} ({len(test_set)/total*100:.1f}%)")
        
        return {
            "train": len(train_set),
            "val": len(val_set),
            "test": len(test_set)
        }
    
    @staticmethod
    def stratified_split(input_file: str, 
                        output_dir: str,
                        stratify_by: str = "error_type") -> Dict[str, int]:
        """Split dataset while keeping error type distribution"""
        
        with open(input_file, 'r') as f:
            all_errors = json.load(f)
        
        # Group by stratification column
        groups = {}
        for error in all_errors:
            key = error.get(stratify_by, "unknown")
            if key not in groups:
                groups[key] = []
            groups[key].append(error)
        
        # Split each group
        train_set = []
        val_set = []
        test_set = []
        
        for group_key, group_errors in groups.items():
            random.shuffle(group_errors)
            total = len(group_errors)
            train_end = int(total * 0.7)
            val_end = train_end + int(total * 0.15)
            
            train_set.extend(group_errors[:train_end])
            val_set.extend(group_errors[train_end:val_end])
            test_set.extend(group_errors[val_end:])
        
        # Shuffle final sets
        random.shuffle(train_set)
        random.shuffle(val_set)
        random.shuffle(test_set)
        
        # Save
        os.makedirs(output_dir, exist_ok=True)
        
        with open(f"{output_dir}/train.json", 'w') as f:
            json.dump(train_set, f, indent=2)
        
        with open(f"{output_dir}/val.json", 'w') as f:
            json.dump(val_set, f, indent=2)
        
        with open(f"{output_dir}/test.json", 'w') as f:
            json.dump(test_set, f, indent=2)
        
        return {
            "train": len(train_set),
            "val": len(val_set),
            "test": len(test_set)
        }

```

---

## Part 3: Complete Preprocessing Workflow

```python
# preprocess_all.py

def preprocess_dataset_complete():
    """Full preprocessing pipeline"""
    
    # Step 1: Normalize raw errors
    print("Step 1: Normalizing raw errors...")
    DatasetNormalizer.normalize_dataset(
        "datasets/raw_errors/collected_errors.json",
        "datasets/normalized_errors.json"
    )
    
    # Step 2: Annotate errors
    print("Step 2: Creating annotations...")
    assistant = AnnotationAssistant()
    assistant.generate_batch_annotations(
        "datasets/normalized_errors.json",
        "datasets/annotations"
    )
    print("✓ Review files in datasets/annotations/ and fill in explanations")
    input("Press enter when annotations are complete...")
    
    # Step 3: Merge annotations back into dataset
    print("Step 3: Merging annotations...")
    final_dataset = merge_annotations_into_dataset(
        "datasets/normalized_errors.json",
        "datasets/annotations"
    )
    
    # Step 4: Split into train/val/test
    print("Step 4: Splitting dataset...")
    DatasetSplitter.stratified_split(
        "datasets/final_dataset.json",
        "datasets/splits",
        stratify_by="error_type"
    )
    
    # Step 5: Generate preprocessing report
    print("Step 5: Generating preprocessing report...")
    generate_preprocessing_report("datasets/splits")
    
    print("\n✓ Preprocessing complete!")
    print("Training data ready in: datasets/splits/train.json")
    print("Validation data ready in: datasets/splits/val.json")
    print("Test data ready in: datasets/splits/test.json")

def merge_annotations_into_dataset(normalized_file: str, 
                                   annotations_dir: str) -> str:
    """Merge annotation files back into main dataset"""
    
    with open(normalized_file, 'r') as f:
        errors = json.load(f)
    
    # Load annotations
    import glob
    annotation_files = glob.glob(f"{annotations_dir}/*_annotation.json")
    annotations = {}
    
    for ann_file in annotation_files:
        with open(ann_file, 'r') as f:
            ann = json.load(f)
            annotations[ann["error_id"]] = ann
    
    # Merge
    for error in errors:
        error_id = error["id"]
        if error_id in annotations:
            ann = annotations[error_id]
            error["explanation"] = {
                "what": ann.get("what_statement", ""),
                "why": ann.get("why_statement", ""),
                "how": ann.get("how_statement", ""),
                "educational_note": ann.get("educational_note", "")
            }
            error["suggested_fixes"] = ann.get("suggested_fixes", [])
            error["verified"] = ann.get("verified_by", "") != ""
    
    output_file = "datasets/final_dataset.json"
    with open(output_file, 'w') as f:
        json.dump(errors, f, indent=2)
    
    return output_file

def generate_preprocessing_report(dataset_dir: str):
    """Generate statistics report"""
    
    # Load splits
    with open(f"{dataset_dir}/train.json") as f:
        train = json.load(f)
    with open(f"{dataset_dir}/val.json") as f:
        val = json.load(f)
    with open(f"{dataset_dir}/test.json") as f:
        test = json.load(f)
    
    report = f"""
    PREPROCESSING REPORT
    ====================
    
    Dataset Structure:
    - Training Set: {len(train)} examples
    - Validation Set: {len(val)} examples
    - Test Set: {len(test)} examples
    - Total: {len(train) + len(val) + len(test)} examples
    
    Language Distribution:
    - C: {sum(1 for e in train + val + test if e['language'] == 'c')}
    - Python: {sum(1 for e in train + val + test if e['language'] == 'python')}
    
    Error Type Distribution:
    """
    
    # Count error types
    error_types = {}
    for dataset in [train, val, test]:
        for error in dataset:
            et = error['error_type']
            error_types[et] = error_types.get(et, 0) + 1
    
    for et, count in sorted(error_types.items(), key=lambda x: -x[1]):
        report += f"    - {et}: {count}\n"
    
    # Save report
    with open(f"{dataset_dir}/preprocessing_report.txt", 'w') as f:
        f.write(report)
    
    print(report)

```

---

## Week 6 Summary

✅ Annotation framework created  
✅ Text preprocessing module implemented  
✅ Dataset normalization pipeline built  
✅ Train/val/test splitting logic developed  
✅ Complete preprocessing workflow documented  
✅ Error examples prepared for annotation  

Next: Week 7 will set up the AI model architecture
