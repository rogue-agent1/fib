#!/usr/bin/env python3
"""fib - Fibonacci sequence generator with options. Zero deps."""
import sys
def fib_gen(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    if "--check" in sys.argv:
        # Check if number is Fibonacci
        a, b = 0, 1
        while b < n: a, b = b, a + b
        print(f"{n} {'is' if b == n or a == n else 'is NOT'} a Fibonacci number")
    elif "--sum" in sys.argv:
        print(f"Sum of first {n} Fibonacci numbers: {sum(fib_gen(n))}")
    else:
        print(" ".join(str(x) for x in fib_gen(n)))
if __name__ == "__main__": main()
