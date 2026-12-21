# 上下文管理器——自动计时 with 块

from contextlib import contextmanager as 上下文管理器
from time import perf_counter


@上下文管理器
def 计时(名称="代码块"):
    """计时 with 块，退出时自动打印耗时。"""
    开始时间 = perf_counter()
    try:
        yield
    finally:
        耗时 = perf_counter() - 开始时间
        print(f"{名称}耗时：{耗时:.6f} 秒")


if __name__ == "__main__":
    with 计时("示例"):
        sum(range(100000))

