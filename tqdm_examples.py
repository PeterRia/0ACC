"""
tqdm 进度条完整示例教程
=======================

tqdm (taqaddum) 是一个 Python 进度条库，可以在终端显示美观、快速的进度条。
名称来源于阿拉伯语 "taqaddum"，意为"进步"。

安装: pip install tqdm

本教程展示了 tqdm 的各种用法，从基础到高级，适合初学者学习。
"""
# test git
import time
import random
from tqdm import tqdm, trange
from tqdm.notebook import tqdm as tqdm_notebook
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import itertools

# ============================================================================
# 1. 最基础的用法 - tqdm() 包装可迭代对象
# ============================================================================

print("\n" + "="*60)
print("1. 基础用法：进度条包装列表")
print("="*60)

# 假设我们要处理 100 万条数据（这里用小数字演示）
data = range(100)

# 使用 tqdm 包装，自动显示进度条
# tqdm 会自动计算总数、显示进度百分比、剩余时间等
for i in tqdm(data, desc="处理数据中"):
    # 模拟一些耗时操作
    time.sleep(0.01)

# 输出示例：
# 处理数据中: 100%|████████████| 100/100 [00:01<00:00, 71.23it/s]


# ============================================================================
# 2. 使用 trange - tqdm(range()) 的简写
# ============================================================================

print("\n" + "="*60)
print("2. trange 用法：tqdm(range()) 的简写")
print("="*60)

# trange 是 tqdm(range()) 的简化写法
for i in trange(50, desc="下载文件"):
    time.sleep(0.02)

# trange 也支持 range() 的所有参数
for i in trange(10, 20, 2, desc="带步长的进度"):
    time.sleep(0.05)


# ============================================================================
# 3. 自定义进度条描述
# ============================================================================

print("\n" + "="*60)
print("3. 自定义描述信息")
print("="*60)

# desc 参数设置进度条前的描述文字
tasks = ["处理图片", "压缩视频", "上传文件", "发送邮件"]

for task in tqdm(tasks, desc="任务队列"):
    time.sleep(0.3)


# ============================================================================
# 4. 动态更新描述和后缀
# ============================================================================

print("\n" + "="*60)
print("4. 动态更新描述和后缀信息")
print("="*60)

# 使用 set_description() 动态更新描述
# 使用 set_postfix() 显示额外的实时信息
pbar = tqdm(range(10), desc="训练模型")

for epoch in pbar:
    # 模拟训练过程
    loss = 1.0 - (epoch * 0.1)  # loss 逐渐减小
    accuracy = 0.5 + (epoch * 0.05)  # accuracy 逐渐提高
    time.sleep(0.5)

    # 动态更新进度条信息
    pbar.set_description(f"训练中 (Epoch {epoch})")
    pbar.set_postfix({
        'loss': f'{loss:.4f}',
        'acc': f'{accuracy:.2%}'
    })

# 输出会显示：
# 训练中 (Epoch 5): 60%|██████    | 6/10 [00:03<00:02, 0.53it/s, loss=0.5000, acc=0.75%]


# ============================================================================
# 5. 手动控制进度条（适用于不确定总数的场景）
# ============================================================================

print("\n" + "="*60)
print("5. 手动控制进度条")
print("="*60)

# 当不知道具体总数时，可以使用手动更新
with tqdm(total=100, desc="复制文件") as pbar:
    for file_size in [10, 25, 40, 15, 10]:
        # 模拟复制每个文件
        time.sleep(0.3)
        # 手动更新进度
        pbar.update(file_size)


# ============================================================================
# 6. 嵌套进度条 - 多层循环
# ============================================================================

print("\n" + "="*60)
print("6. 嵌套进度条（多层循环）")
print("="*60)

# 外层处理用户，内层处理用户的照片
users = ["张三", "李四", "王五"]
photos_per_user = 5

for user in tqdm(users, desc="处理用户", position=0):
    for photo in tqdm(range(photos_per_user),
                      desc=f"{user}的照片",
                      position=1,
                      leave=False):
        time.sleep(0.2)
        # position=0 表示第一行，position=1 表示第二行
        # leave=False 表示完成后不保留该行


# ============================================================================
# 7. 处理字典和列表推导式
# ============================================================================

print("\n" + "="*60)
print("7. 在列表推导式中使用 tqdm")
print("="*60)

# tqdm 可以包装任何可迭代对象
result = [x**2 for x in tqdm(range(1000), desc="计算平方")]

# 字典推导式
squares = {x: x**2 for x in tqdm(range(100), desc="构建字典")}


# ============================================================================
# 8. 读取大文件时的进度显示
# ============================================================================

print("\n" + "="*60)
print("8. 读取大文件并显示进度")
print("="*60)

# 先创建一个示例文件
with open("example.txt", "w", encoding="utf-8") as f:
    for i in range(1000):
        f.write(f"这是第 {i} 行数据\n")

# 读取文件并显示进度
with open("example.txt", "r", encoding="utf-8") as f:
    total_lines = sum(1 for _ in f)  # 计算总行数
    f.seek(0)  # 回到文件开头

    for line in tqdm(f, total=total_lines, desc="读取文件"):
        # 处理每一行
        pass  # 这里可以添加处理逻辑


# ============================================================================
# 9. 多线程/多进程并发时的进度条
# ============================================================================

print("\n" + "="*60)
print("9. 多线程并发任务（带进度条）")
print("="*60)

def process_item(item):
    """模拟处理一个项目的函数"""
    time.sleep(random.uniform(0.1, 0.3))
    return item * 2

# 多线程处理
items = range(50)

# 创建共享的进度条
with tqdm(total=len(items), desc="多线程处理") as pbar:
    def update_progress(result):
        pbar.update(1)
        return result

    with ThreadPoolExecutor(max_workers=5) as executor:
        # 使用 map 处理所有项目
        results = list(executor.map(process_item, items))
        pbar.update(len(items))  # 完成后更新


# ============================================================================
# 10. 自定义进度条样式和颜色
# ============================================================================

print("\n" + "="*60)
print("10. 自定义进度条样式")
print("="*60)

# 不同的进度条样式
styles = {
    "默认": None,
    "ASCII": "░▒█",  # 使用 ASCII 字符
    "方块": "1234",  # 使用数字
}

for style_name, chars in styles.items():
    for _ in tqdm(range(20), desc=style_name, ascii=chars):
        time.sleep(0.1)


# ============================================================================
# 11. 条件进度条 - 根据情况显示或隐藏
# ============================================================================

print("\n" + "="*60)
print("11. 条件显示进度条")
print("="*60)

# 使用 mininterval 和 miniters 控制更新频率
# 当更新很频繁时，减少刷新次数可以提高性能
for _ in tqdm(range(10000), desc="高频操作", mininterval=0.5):
    # 即使循环很快，进度条最多每0.5秒更新一次
    pass


# ============================================================================
# 12. 进度条颜色主题（Windows终端支持有限）
# ============================================================================

print("\n" + "="*60)
print("12. 不同颜色的进度条")
print("="*60)

# 不同状态的颜色（取决于终端支持）
for i in tqdm(range(50), desc="蓝色进度", colour="blue"):
    time.sleep(0.05)

for i in tqdm(range(50), desc="绿色进度", colour="green"):
    time.sleep(0.05)


# ============================================================================
# 13. 实际应用：批量下载文件模拟
# ============================================================================

print("\n" + "="*60)
print("13. 实际应用：批量下载文件模拟")
print("="*60)

urls = [
    "https://example.com/file1.zip",
    "https://example.com/file2.pdf",
    "https://example.com/file3.jpg",
    "https://example.com/file4.mp4",
    "https://example.com/file5.png",
]

def download_file(url):
    """模拟下载文件"""
    size = random.randint(10, 100)  # 随机文件大小（MB）
    downloaded = 0

    # 为每个文件创建独立的进度条
    filename = url.split("/")[-1]
    with tqdm(total=size,
              unit="MB",
              unit_scale=True,
              desc=f"下载 {filename}",
              position=len(urls) - urls.index(url),
              leave=True) as pbar:

        while downloaded < size:
            # 模拟下载速度波动
            chunk = random.uniform(1, 10)
            downloaded += chunk
            downloaded = min(downloaded, size)
            time.sleep(0.1)
            pbar.update(chunk - (chunk if downloaded >= size else 0))
            pbar.set_postfix({"速度": f"{random.uniform(1, 10):.1f} MB/s"})

# 模拟批量下载
for url in urls:
    download_file(url)


# ============================================================================
# 14. 进度条保存和恢复（用于长时间任务）
# ============================================================================

print("\n" + "="*60)
print("14. 使用进度条记录器")
print("="*60)

# 可以将进度保存到文件，用于恢复
from tqdm import tqdm

# 模拟一个长时间任务，记录进度到文件
progress_file = "progress.txt"
try:
    # 尝试读取之前的进度
    with open(progress_file, "r") as f:
        start = int(f.read().strip())
except FileNotFoundError:
    start = 0

total = 100
pbar = tqdm(total=total, initial=start, desc="恢复进度任务")

for i in range(start, total):
    time.sleep(0.02)
    # 保存进度
    with open(progress_file, "w") as f:
        f.write(str(i + 1))
    pbar.update(1)

# 清理进度文件
import os
if os.path.exists(progress_file):
    os.remove(progress_file)


# ============================================================================
# 15. 处理生成器（无限序列）
# ============================================================================

print("\n" + "="*60)
print("15. 处理生成器/无限序列")
print("="*60)

def data_generator():
    """生成无限的数据流"""
    i = 0
    while i < 100:
        yield i
        i += 1
        time.sleep(0.05)

# 使用 tqdm 包装生成器
count = 0
for _ in tqdm(data_generator(), total=100, desc="处理数据流"):
    count += 1


# ============================================================================
# 16. 在 Pandas DataFrame 中使用 tqdm
# ============================================================================

print("\n" + "="*60)
print("16. 在 Pandas DataFrame 中使用进度条")
print("="*60)

# 演示如何在 pandas 中使用 tqdm
try:
    import pandas as pd
    from tqdm import tqdm
    tqdm.pandas()  # 初始化 tqdm 在 pandas 中的应用

    # 创建示例 DataFrame
    df = pd.DataFrame({
        'id': range(100),
        'value': [random.random() for _ in range(100)]
    })

    # 使用 progress_apply 代替 apply
    result = df['value'].progress_apply(lambda x: x * 2)
    print("Pandas 操作完成！")
except ImportError:
    print("提示：安装 pandas 可运行此示例: pip install pandas")


# ============================================================================
# 总结
# ============================================================================

print("\n" + "="*60)
print("tqdm 核心功能总结")
print("="*60)

summary = """
tqdm 的核心优势：
├─ 🎯 自动计算：进度、百分比、速度、剩余时间
├─ 🎨 美观显示：多种样式和颜色可选
├─ 🔧 灵活控制：手动更新、嵌套、条件显示
├─ ⚡ 高性能：最小化对原代码性能的影响
├─ 🔌 广泛兼容：支持列表、生成器、文件、多线程等
├─ 💻 多场景适用：数据处理、机器学习训练、文件传输等
└─ 📝 易于使用：一行代码即可集成

常用参数：
├─ desc: 进度条描述文字
├─ total: 总数
├─ unit: 单位（如 "it", "MB"）
├─ unit_scale: 自动缩放单位（K, M, G）
├─ colour: 颜色（"blue", "green" 等）
├─ ascii: 使用 ASCII 字符
├─ leave: 完成后是否保留显示
├─ position: 多进度条的位置
├─ mininterval: 最小刷新间隔
└─ ncols: 进度条宽度

常用方法：
├─ update(n): 手动增加 n 个单位进度
├─ set_description(s): 更新描述
├─ set_postfix(dict): 更新额外信息
├─ close(): 手动关闭进度条
└─ write(s): 在进度条外输出信息
"""

print(summary)

# 清理示例文件
try:
    os.remove("example.txt")
except:
    pass

print("\n✅ 所有示例运行完成！")
print("💡 提示：将进度条集成到你的代码中，只需包装可迭代对象即可！")
