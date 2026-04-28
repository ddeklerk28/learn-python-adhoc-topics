import math
import time


def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time} seconds")
        return result
    return wrapper

@timer_decorator
def gen_primes(start, end, upper_bound_func):
    for num in range(start, end + 1):
        if num < 2:
            continue
        is_prime = True
        upper_bound = upper_bound_func(num)
        for i in range(2, upper_bound + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
    return "stop"

prime_generator = gen_primes(1, 1_000_000, lambda x: math.ceil(math.sqrt(x)))
for prime in prime_generator:
    print(prime)