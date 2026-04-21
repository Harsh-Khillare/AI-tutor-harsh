"""CLI Interface for AI Tutor"""

import click
import json
import os
from pathlib import Path
from typing import Optional
from datetime import datetime
from colorama import init, Fore, Back, Style

# Initialize colorama for cross-platform color support
init(autoreset=True)

from .ai_tutor import AITutor
from .error_collector import CompilerErrorCollector
from .error_generator import ErrorDataset
from .dataset import DataProcessor, ErrorExplanationDataset, DataPreprocessor
from .trainer import ErrorExplanationTrainer
from .model import T5ErrorExplainer
from transformers import T5Tokenizer
from .config import Config


class ColorOutput:
    """Helper for colored output"""
    
    @staticmethod
    def error(msg: str):
        """Print error in red"""
        click.echo(Fore.RED + f"❌ ERROR: {msg}" + Style.RESET_ALL)
    
    @staticmethod
    def success(msg: str):
        """Print success in green"""
        click.echo(Fore.GREEN + f"✓ {msg}" + Style.RESET_ALL)
    
    @staticmethod
    def info(msg: str):
        """Print info in cyan"""
        click.echo(Fore.CYAN + f"ℹ {msg}" + Style.RESET_ALL)
    
    @staticmethod
    def warning(msg: str):
        """Print warning in yellow"""
        click.echo(Fore.YELLOW + f"⚠ WARNING: {msg}" + Style.RESET_ALL)
    
    @staticmethod
    def debug(msg: str):
        """Print debug in magenta"""
        click.echo(Fore.MAGENTA + f"🔧 DEBUG: {msg}" + Style.RESET_ALL)
    
    @staticmethod
    def header(msg: str):
        """Print header in blue"""
        click.echo(Fore.BLUE + f"\n{'='*60}")
        click.echo(f"{msg}".center(60))
        click.echo(f"{'='*60}\n" + Style.RESET_ALL)


@click.group()
@click.version_option(version="1.0.0", message="AI Error Tutor v%(version)s")
def cli():
    """AI Error Tutor - Educational compiler error explanations"""
    pass


@cli.command()
@click.argument('source_file', type=click.Path(exists=True))
@click.option('--compiler', type=click.Choice(['gcc', 'clang', 'python']), default='gcc',
              help='Compiler to use')
@click.option('--verbose', is_flag=True, help='Verbose output')
@click.option('--educational-level', type=click.Choice(['beginner', 'intermediate', 'advanced']),
              default='beginner', help='Educational level for explanations')
@click.option('--model', default='t5-base', help='T5 model to use')
@click.option('--device', type=click.Choice(['cuda', 'cpu']), default='cuda',
              help='Device to use')
def explain(source_file, compiler, verbose, educational_level, model, device):
    """Explain errors in a source file"""
    
    ColorOutput.header("AI ERROR TUTOR - Explanation Mode")

    # Ask for user profile (simple CLI input)
    user_profile = {}
    click.echo("Select explanation style: [default/friendly/formal]")
    style = click.prompt("Style", default="default")
    user_profile["style"] = style
    click.echo("Show code examples in explanations? [y/n]")
    show_examples = click.prompt("Examples", default="y")
    user_profile["examples"] = show_examples.lower() == "y"
    user_profile["level"] = educational_level

    try:
        # Auto-detect device availability
        import torch
        if device == 'cuda':
            if not torch.cuda.is_available():
                ColorOutput.warning("CUDA not available, falling back to CPU")
                device = 'cpu'
            else:
                ColorOutput.success(f"Using CUDA device: {torch.cuda.get_device_name(0)}")
        else:
            ColorOutput.info("Using CPU for inference")

        # Initialize collector
        collector = CompilerErrorCollector()

        # Collect errors
        ColorOutput.info(f"Compiling {source_file} with {compiler}...")

        if compiler == 'gcc':
            diagnostics = collector.compile_c_with_gcc(source_file)
        elif compiler == 'clang':
            diagnostics = collector.compile_c_with_clang(source_file)
        else:  # python
            diagnostics = collector.run_python(source_file)

        if not diagnostics:
            ColorOutput.success("No errors found! 🎉")
            return

        # Read source code
        with open(source_file, 'r') as f:
            code = f.read()

        # Initialize tutor
        ColorOutput.info(f"Loading T5 model ({model}) on {device}...")
        tutor = AITutor(model, device)

        # Process each diagnostic
        for i, diagnostic in enumerate(diagnostics, 1):
            click.echo()
            click.echo(Fore.RED + f"{'─'*60}")
            click.echo(f"Error {i}/{len(diagnostics)}".center(60) + Style.RESET_ALL)
            click.echo(Fore.RED + f"{'─'*60}" + Style.RESET_ALL)
            click.echo()

            # Show original error
            click.echo(Fore.RED + f"Error Type: {diagnostic.error_type}")
            click.echo(f"File: {diagnostic.file}:{diagnostic.line}:{diagnostic.column}")
            click.echo(f"Message: {diagnostic.message}" + Style.RESET_ALL)
            click.echo()

            # Visualize error location in code
            code_lines = code.splitlines()
            error_line = getattr(diagnostic, 'line', None)
            if error_line and 1 <= error_line <= len(code_lines):
                click.echo(Fore.BLUE + "Code Snippet:")
                for idx, line_text in enumerate(code_lines[max(0, error_line-3):error_line+2], start=max(1, error_line-2)):
                    if idx == error_line:
                        click.echo(Fore.RED + f"{idx:>3}: {line_text}   <-- Error here" + Style.RESET_ALL)
                    else:
                        click.echo(f"{idx:>3}: {line_text}")
                click.echo()

            # Generate explanation
            ColorOutput.info("Generating personalized explanation...")
            explanation = tutor.explain_diagnostic(
                diagnostic, code, educational_level, user_profile=user_profile
            )

            # Display explanation
            click.echo(Fore.GREEN + "EXPLANATION:")

            # Check if we have a good explanation
            ai_explanation = explanation['explanation']
            if not ai_explanation or ai_explanation.lower() in ['false', 'true', ''] or len(ai_explanation) < 10:
                # Fallback: use error generator's built-in explanation
                try:
                    if diagnostic.error_type == 'undefined_variable':
                        fallback = "The variable used in this line has not been declared. Variables must be declared with a type before use."
                    elif diagnostic.error_type == 'missing_semicolon':
                        fallback = "This statement is missing a semicolon at the end. In C/Java, statements must end with ';'."
                    elif diagnostic.error_type == 'type_mismatch':
                        fallback = "You're trying to assign a value of one type to a variable of a different type. Ensure the types match."
                    elif diagnostic.error_type == 'name_error':
                        fallback = "You used a variable name that hasn't been defined yet. Check the spelling and ensure you've created the variable first."
                    else:
                        fallback = diagnostic.message

                    click.echo(Fore.YELLOW + "(Using fallback explanation) " + Fore.GREEN + fallback + Style.RESET_ALL)
                except:
                    click.echo(Fore.YELLOW + diagnostic.message + Style.RESET_ALL)
            else:
                click.echo(ai_explanation + Style.RESET_ALL)

            click.echo()

            # Show context if verbose
            if verbose and explanation['context']:
                ColorOutput.debug("Context Information:")
                click.echo(f"  Available variables: {explanation['context'].get('available_variables', [])}")
                click.echo(f"  Function: {explanation['context'].get('function_context', 'N/A')}")
                click.echo()

            # Show security note if applicable
            if not explanation['is_secure']:
                ColorOutput.warning(f"Security Note: {explanation['security_note']}")
                click.echo()

        # Show statistics if verbose
        if verbose:
            ColorOutput.debug("Statistics:")
            stats = tutor.get_statistics()
            click.echo(f"  Total explanations: {stats['total_explanations']}")
            click.echo(f"  Cache hits: {stats.get('cache_hits', 0)}")
            click.echo(f"  Average generation time: {stats.get('avg_generation_time', 0):.2f}s")
            click.echo()

        ColorOutput.success("Done!")

        # Error analytics dashboard (basic)
        error_types = [getattr(d, 'error_type', 'unknown') for d in diagnostics]
        from collections import Counter
        error_counts = Counter(error_types)
        click.echo(Fore.MAGENTA + "\nError Analytics Dashboard:")
        click.echo("Most common error types in this run:")
        for etype, count in error_counts.most_common():
            click.echo(f"  {etype}: {count} time(s)")
        click.echo("Tip: Focus on understanding and fixing your most frequent errors!")

    except FileNotFoundError as e:
        ColorOutput.error(f"File not found: {e}")
    except Exception as e:
        ColorOutput.error(f"An error occurred: {e}")
        if verbose:
            import traceback
            traceback.print_exc()


@cli.command()
@click.option('--output', default='datasets/synthetic_errors.json', help='Output file')
@click.option('--count', default=50, help='Number of errors to generate')
def generate_dataset(output, count):
    """Generate synthetic error dataset"""
    
    ColorOutput.header("Dataset Generation")
    
    try:
        ColorOutput.info(f"Generating {count} synthetic errors...")
        
        dataset = ErrorDataset()
        
        # Generate errors until we have enough
        while len(dataset.errors) < count:
            dataset.generate_default_dataset()
        
        # Trim to exact count
        dataset.errors = dataset.errors[:count]
        
        # Create output directory
        os.makedirs(os.path.dirname(output) or '.', exist_ok=True)
        
        # Save dataset
        dataset.save_to_json(output)
        
        ColorOutput.success(f"Generated {len(dataset.errors)} errors")
        ColorOutput.success(f"Saved to {output}")
        
    except Exception as e:
        ColorOutput.error(f"Failed to generate dataset: {e}")


@cli.command()
@click.option('--data', default='datasets/synthetic_errors.json', help='Input data file')
@click.option('--model', default='t5-base', help='T5 model to train')
@click.option('--epochs', default=3, help='Number of training epochs')
@click.option('--batch-size', default=8, help='Batch size')
@click.option('--output', default='models/fine_tuned_t5', help='Output directory')
@click.option('--device', type=click.Choice(['cuda', 'cpu']), default='cuda', help='Device')
def train(data, model, epochs, batch_size, output, device):
    """Train T5 model on error dataset"""
    
    ColorOutput.header("Model Training")
    
    try:
        # Auto-detect device availability
        import torch
        if device == 'cuda':
            if not torch.cuda.is_available():
                ColorOutput.warning("CUDA not available, falling back to CPU")
                device = 'cpu'
            else:
                ColorOutput.success(f"Using CUDA device: {torch.cuda.get_device_name(0)}")
        else:
            ColorOutput.info("Using CPU for training")
        
        # Load data
        ColorOutput.info(f"Loading data from {data}...")
        processor = DataProcessor()
        errors = processor.load_errors_from_json(data)
        data_points = processor.create_data_points(errors)
        
        ColorOutput.success(f"Loaded {len(data_points)} training examples")
        
        # Split data
        ColorOutput.info("Splitting data into train/val/test...")
        train_data, val_data, test_data = processor.split_dataset(data_points)
        
        click.echo(f"  Train: {len(train_data)}")
        click.echo(f"  Val: {len(val_data)}")
        click.echo(f"  Test: {len(test_data)}")
        click.echo()
        
        # Load model and tokenizer
        ColorOutput.info(f"Loading {model}...")
        from transformers import T5ForConditionalGeneration, T5Tokenizer
        
        tokenizer = T5Tokenizer.from_pretrained(model)
        t5_model = T5ForConditionalGeneration.from_pretrained(model)
        t5_model.to(device)
        
        # Create data loaders
        ColorOutput.info("Creating data loaders...")
        train_loader = processor.create_data_loader(
            train_data, tokenizer, batch_size, shuffle=True
        )
        val_loader = processor.create_data_loader(
            val_data, tokenizer, batch_size, shuffle=False
        )
        
        # Initialize trainer
        ColorOutput.info("Initializing trainer...")
        trainer = ErrorExplanationTrainer(t5_model, device)
        
        # Train
        ColorOutput.info("Starting training...")
        history = trainer.train(train_loader, val_loader, epochs, output)
        
        # Save model
        os.makedirs(output, exist_ok=True)
        t5_model.save_pretrained(output)
        tokenizer.save_pretrained(output)
        
        ColorOutput.success(f"Model saved to {output}")
        ColorOutput.success("Training completed!")
        
    except Exception as e:
        ColorOutput.error(f"Training failed: {e}")
        import traceback
        traceback.print_exc()


@cli.command()
@click.option('--model', default='t5-base', help='T5 model to test')
@click.option('--device', type=click.Choice(['cuda', 'cpu']), default='cuda', help='Device')
def test_model(model, device):
    """Test T5 model with sample errors"""
    
    ColorOutput.header("Model Testing")
    
    try:
        # Auto-detect device availability
        import torch
        if device == 'cuda':
            if not torch.cuda.is_available():
                ColorOutput.warning("CUDA not available, falling back to CPU")
                device = 'cpu'
            else:
                ColorOutput.success(f"Using CUDA device: {torch.cuda.get_device_name(0)}")
        else:
            ColorOutput.info("Using CPU for testing")
        
        ColorOutput.info(f"Loading model {model} on {device}...")
        tutor = AITutor(model, device)
        
        # Test samples
        test_samples = [
            ("error: 'x' was not declared in this scope", "int result = x + 5;"),
            ("error: expected ';' before 'printf'", "int x = 5"),
            ("NameError: name 'undefined_var' is not defined", "result = undefined_var * 2"),
        ]
        
        for i, (error, context) in enumerate(test_samples, 1):
            click.echo(Fore.CYAN + f"\nTest {i}:")
            click.echo(f"Error: {error}")
            click.echo(f"Context: {context}")
            
            ColorOutput.info("Generating explanation...")
            explanation = tutor.explain_error(error, context)
            
            click.echo(Fore.GREEN + f"Explanation: {explanation}" + Style.RESET_ALL)
        
        ColorOutput.success("Model test completed!")
        
    except Exception as e:
        ColorOutput.error(f"Model test failed: {e}")


@cli.command()
def version():
    """Show version information"""
    ColorOutput.header("AI Error Tutor")
    click.echo("Version: 1.0.0")
    click.echo("Model: T5-base")
    click.echo("Framework: Hugging Face Transformers")
    click.echo()


if __name__ == '__main__':
    cli()
