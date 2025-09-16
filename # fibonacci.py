# fibonacci.py
def calculate_fibonacci(n):
    """Return the first n Fibonacci numbers as a list."""
    a, b = 0, 1
    sequence = []
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

if __name__ == "__main__":
    num_terms = 11
    fib_sequence = calculate_fibonacci(num_terms)
    print(f"The first {num_terms} Fibonacci numbers are:")
    print(fib_sequence)
