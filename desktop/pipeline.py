"""本地文件自动分类流水线（accuracy 口径）。

输入:  {"values": [int, ...]}
输出:  {"label": sum(values) % LABELS}

实现为无状态纯函数：不修改输入、不保留跨批状态，
因此天然满足确定性、reset 隔离与内存稳定的要求。
"""

LABELS = 12


def prepare(items):
    """预扫描阶段。当前实现无需预处理，仅校验可迭代即可。"""
    if items is None:
        return
    # 不缓存任何内容，避免二次运行内存增长。
    return None


def process(batch, options=None):
    """对一批条目分类，返回与输入等长的结果列表。"""
    if not batch:
        return []
    labels = LABELS
    return [{"label": sum(item["values"]) % labels} for item in batch]


def reset():
    """清空跨批状态。无状态实现下为 no-op。"""
    return None
