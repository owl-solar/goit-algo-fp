def greedy_algorithm(items, budget):
    """Selects items by maximizing calorie/cost ratio."""
    # Sort items by calorie-to-cost efficiency
    sorted_items = sorted(items.items(), 
                         key=lambda x: x[1]['calories'] / x[1]['cost'], 
                         reverse=True)
    
    selected_items = []
    total_calories = 0
    remaining_budget = budget
    
    for name, info in sorted_items:
        if remaining_budget >= info['cost']:
            remaining_budget -= info['cost']
            selected_items.append(name)
            total_calories += info['calories']
            
    return selected_items, total_calories

def dynamic_programming(items, budget):
    """Finds the optimal set of items using a 2D DP table."""
    names = list(items.keys())
    n = len(names)
    
    # dp[i][w] = max calories using first i items within budget w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        item_name = names[i-1]
        cost = items[item_name]['cost']
        calories = items[item_name]['calories']
        
        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-cost] + calories)
            else:
                dp[i][w] = dp[i-1][w]
    
    # Backtrack to find selected item names
    chosen_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            item_name = names[i-1]
            chosen_items.append(item_name)
            w -= items[item_name]['cost']
            
    return chosen_items, dp[n][budget]