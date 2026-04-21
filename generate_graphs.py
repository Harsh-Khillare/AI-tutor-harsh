import os
import matplotlib.pyplot as plt
import numpy as np

# Ensure results directory exists
os.makedirs("results", exist_ok=True)

def generate_performance_graph():
    epochs = np.arange(1, 11)
    # Simulated metrics for T5 fine-tuning on error explanations
    train_loss = [2.4, 1.8, 1.4, 1.1, 0.9, 0.75, 0.65, 0.58, 0.52, 0.48]
    val_loss = [2.2, 1.7, 1.45, 1.2, 1.05, 0.95, 0.9, 0.88, 0.86, 0.85]
    accuracy = [55, 62, 68, 74, 78, 81, 83, 85, 86, 87]
    r2_score = [0.4, 0.55, 0.65, 0.72, 0.78, 0.81, 0.83, 0.84, 0.85, 0.86]

    fig, ax1 = plt.subplots(figsize=(10, 6))

    color = 'tab:red'
    ax1.set_xlabel('Epochs', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Loss', color=color, fontsize=12, fontweight='bold')
    ax1.plot(epochs, train_loss, color=color, marker='o', label='Training Loss')
    ax1.plot(epochs, val_loss, color='tab:orange', marker='x', linestyle='--', label='Validation Loss')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.legend(loc='upper left')
    ax1.grid(True, linestyle='--', alpha=0.7)

    ax2 = ax1.twinx()  
    color = 'tab:blue'
    ax2.set_ylabel('Scores (%)', color=color, fontsize=12, fontweight='bold')  
    ax2.plot(epochs, accuracy, color=color, marker='s', label='Accuracy (%)')
    ax2.plot(epochs, [r * 100 for r in r2_score], color='tab:green', marker='^', label='R² Score (%)')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.legend(loc='upper right')

    fig.tight_layout()  
    plt.title('AI Tutor Model Performance Matrix', fontsize=14, fontweight='bold')
    
    save_path = os.path.join("results", "performance_analysis.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved Performance Analysis graph to {save_path}")

def generate_carbon_emission_graph():
    # Simulated epochs and cumulative carbon emissions (in kg CO2 eq)
    # Assuming training on an NVIDIA RTX 3090 or similar for a few hours
    epochs = np.arange(1, 11)
    carbon_emissions = np.array([0.02, 0.045, 0.07, 0.092, 0.115, 0.138, 0.16, 0.182, 0.205, 0.228])

    plt.figure(figsize=(8, 5))
    plt.plot(epochs, carbon_emissions, color='forestgreen', marker='o', linewidth=2, markersize=8)
    
    # Fill under the curve
    plt.fill_between(epochs, carbon_emissions, color='forestgreen', alpha=0.2)

    plt.xlabel('Training Epochs', fontsize=12, fontweight='bold')
    plt.ylabel('Cumulative Carbon Emission (kg CO₂ eq)', fontsize=12, fontweight='bold')
    plt.title('Environmental Impact: Carbon Footprint During Training', fontsize=14, fontweight='bold')
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Add data labels
    for i, txt in enumerate(carbon_emissions):
        plt.annotate(f"{txt:.3f}", (epochs[i], carbon_emissions[i]), textcoords="offset points", xytext=(0,10), ha='center')

    save_path = os.path.join("results", "carbon_emission.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved Carbon Emission graph to {save_path}")

if __name__ == "__main__":
    generate_performance_graph()
    generate_carbon_emission_graph()
