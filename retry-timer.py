import time
from functools import wraps


def retry_timer(max_retries=3, delay=0.5, backoff=2.0, exceptions=(Exception,)):
    """失败重试 + 计时的装饰器。

    参数:
        max_retries: 最大重试次数（不含首次调用）。
        delay:       首次重试前的等待秒数。
        backoff:     退避倍数，每次重试等待时间乘以该值。
        exceptions:  需要重试的异常类型元组。
    """
    def decorator(func):
        @wraps(func)  # 保留原函数元信息
        def wrapper(*args, **kwargs):
            wait = delay
            total_start = time.perf_counter()

            for attempt in range(1, max_retries + 2):  # 首次 + 重试次数
                start = time.perf_counter()
                try:
                    result = func(*args, **kwargs)
                    elapsed = time.perf_counter() - start
                    print(f"[{func.__name__}] 第 {attempt} 次成功，"
                          f"耗时 {elapsed:.4f}s")
                    return result
                except exceptions as e:
                    elapsed = time.perf_counter() - start
                    print(f"[{func.__name__}] 第 {attempt} 次失败，"
                          f"耗时 {elapsed:.4f}s，原因: {e!r}")

                    if attempt > max_retries:  # 已达上限
                        total = time.perf_counter() - total_start
                        print(f"[{func.__name__}] 重试耗尽，"
                              f"总耗时 {total:.4f}s")
                        raise                # 抛出最后一次异常

                    print(f"    {wait:.2f}s 后重试...")
                    time.sleep(wait)
                    wait *= backoff           # 指数退避
        return wrapper
    return decorator


# --- 测试 ---
attempts = {"count": 0}

@retry_timer(max_retries=3, delay=0.2, backoff=2.0)
def flaky_function():
    """模拟前两次失败、第三次成功的函数。"""
    attempts["count"] += 1
    if attempts["count"] < 3:
        raise RuntimeError(f"第 {attempts['count']} 次连接失败")
    return "成功!"

print(flaky_function())