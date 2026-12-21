#装饰器
import time;
from functools import wraps

def timer (func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start=time.perf_counter()
        result=func(*args,**kwargs)
        elapsed=time.perf_counter()-start
        print(f"[{slow_function}]Take: {elapsed:.6f}s")
        return result
    return wrapper

@timer
def slow_function(n):
    time.sleep(n)
    return  n*2

result=slow_function(0.5)
print("Return:",result)