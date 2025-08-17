# A dictionary to store calculated Fibonacci numbers
memo = {}

def fibonacci_dp(n):
    """
    Calculates the nth Fibonacci number using dynamic programming
    Args:
        n (int): The position in the sequence (n >=0 ).

    Returns:
        int: The nth Fibonacci number    
    """
    if n <= 1:
        return n
    
    if n in memo:
        return memo[n]
    
    memo[n] = fibonacci_dp(n-1) + fibonacci_dp(n-2)

    return memo[n];
    
for n in range(10):
    print(f"The {n}th fibonacci number is: {fibonacci_dp(n)}")


