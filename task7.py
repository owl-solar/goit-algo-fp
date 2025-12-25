import random
import matplotlib.pyplot as plt

def simulate_dice_rolls(num_rolls=100000):
    """Simulates rolling two dice and calculates sum probabilities."""
    sums_count = {i: 0 for i in range(2, 13)}
    
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        sums_count[die1 + die2] += 1
        
    # Calculate percentages
    probabilities = {s: (count / num_rolls) * 100 for s, count in sums_count.items()}
    
    # Print results table
    print(f"{'Sum':<5} | {'Probability (%)':<15}")
    print("-" * 25)
    for s in range(2, 13):
        print(f"{s:<5} | {probabilities[s]:>14.2f}%")
    
    # Visualize the distribution
    plt.bar(probabilities.keys(), probabilities.values(), color='skyblue', edgecolor='black')
    plt.xlabel('Sum of Two Dice')
    plt.ylabel('Probability (%)')
    plt.title(f'Monte Carlo Simulation of Dice Rolls (n={num_rolls})')
    plt.xticks(range(2, 13))
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

if __name__ == "__main__":
    simulate_dice_rolls()