def fibonacci(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        
        series.append(a)
        a, b = b, a + b
    return series
    
    return series

print("Fibonacci (first 10):", fibonacci(10))
