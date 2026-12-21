#生成器——大文件逐行读取
def read_lines(filepath, encoding="utf-8"):
    with open(filepath, "r", encoding=encoding) as f:
        for line in f:                 # 文件对象本身是迭代器，惰性按行读取
            yield line.rstrip("\n")    # 去掉行尾换行符，保留行内空格


# ---------- 使用示例 ----------

if __name__ == "__main__":
    import os

    # 先造一个测试文件
    demo_file = "demo_big.txt"
    with open(demo_file, "w", encoding="utf-8") as f:
        for i in range(1, 100001):     # 10 万行
            f.write(f"第 {i} 行：这是一些测试数据，编号={i}\n")

    print(f"文件大小: {os.path.getsize(demo_file) / 1e6:.2f} MB")
    print("开始逐行读取...\n")

    # 逐行处理，内存里始终只有一行
    count = 0
    total_len = 0
    for line in read_lines(demo_file):
        count += 1
        total_len += len(line)

        # 只打印前 3 行做演示
        if count <= 3:
            print(f"  [{count}] {line}")

    print(f"\n共读取 {count} 行，总字符数 {total_len}")

    # 生成器可提前停止：只取前 5 行，不会读完整个文件
    print("\n只取前 5 行（提前停止）:")
    gen = read_lines(demo_file)
    for i, line in enumerate(gen):
        if i >= 5:
            break
        print(f"  {line}")
    gen.close()                        # 释放文件句柄

    # 清理测试文件
    os.remove(demo_file)