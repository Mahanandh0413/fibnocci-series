def fibonacci_series(n):
    """
    Generates the first n numbers of the Fibonacci series
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    series = [0, 1]  # starting two numbers
    for i in range(2, n):
        next_num = series[i-1] + series[i-2]
        series.append(next_num)
    
    return series

# Input from user
n = int(input("Enter how many Fibonacci numbers you want: "))
print("Fibonacci series:", fibonacci_series(n))
