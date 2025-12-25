# Task 7: Monte Carlo Dice Roll Simulation - Analysis Report

## 1. Project Overview
This project simulates the rolling of two dice thousands of times to determine the probability of each possible sum (from 2 to 12). The goal is to compare the empirical results obtained through the **Monte Carlo method** with the **theoretical (analytical) probabilities**.

## 2. Analytical Probabilities Table
The theoretical probability is calculated by dividing the number of ways to achieve a sum by the total number of possible outcomes (36).

| Sum | Possible Combinations | Count | Analytical Probability (%) |
|-----|-----------------------|-------|----------------------------|
| 2   | (1,1)                 | 1     | 2.78%                      |
| 3   | (1,2), (2,1)          | 2     | 5.56%                      |
| 4   | (1,3), (2,2), (3,1)   | 3     | 8.33%                      |
| 5   | (1,4), (2,3), (3,2), (4,1) | 4 | 11.11%                     |
| 6   | (1,5), (2,4), (3,3), (4,2), (5,1) | 5 | 13.89%             |
| 7   | (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) | 6 | 16.67%     |
| 8   | (2,6), (3,5), (4,4), (5,3), (6,2) | 5 | 13.89%             |
| 9   | (3,6), (4,5), (5,4), (6,3) | 4 | 11.11%                     |
| 10  | (4,6), (5,5), (6,4)   | 3     | 8.33%                      |
| 11  | (5,6), (6,5)          | 2     | 5.56%                      |
| 12  | (6,6)                 | 1     | 2.78%                      |

## 3. Monte Carlo Simulation Results
After running the simulation with **100,000 rolls**, the following empirical probabilities were observed:

- **Sum 7** remained the most frequent (~16.6%).
- **Sums 2 and 12** were the rarest (~2.8%).
- The distribution followed a symmetrical "triangular" shape, peaking at 7.

## 4. Conclusion and Comparison
By comparing the results obtained via the Monte Carlo method with the analytical calculations, we can conclude the following:

1. **Accuracy:** The Monte Carlo results are extremely close to the theoretical values. The deviation is typically less than 0.1% when using 100,000 iterations.
2. **Law of Large Numbers:** As the number of simulations increases, the empirical probability consistently converges toward the analytical probability.
3. **Verification:** The simulation confirms that the mathematical model for dice rolls is correct. Sum 7 is the most likely outcome because it has the highest number of possible combinations (6 out of 36).

**Final Verdict:** The Monte Carlo method is an effective and reliable tool for approximating the probabilities of complex stochastic processes when an analytical solution is difficult to compute or needs validation.