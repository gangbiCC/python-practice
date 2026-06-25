import re
from collections import Counter


def count_words(file_path: str) -> dict[str, int]:
    """
    统计指定文本文件中每个单词出现的次数。

    参数:
        file_path: 文本文件的路径

    返回:
        dict[str, int]: 单词 -> 出现次数的映射
    """
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    # 使用正则提取所有由字母、数字组成的单词（忽略标点符号）
    words = re.findall(r"[a-zA-Z0-9]+", text.lower())

    return dict(Counter(words))


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("用法: python word_count.py <文件路径>")
        sys.exit(1)

    result = count_words(sys.argv[1])
    for word, count in sorted(result.items(), key=lambda x: (-x[1], x[0])):
        print(f"{word}: {count}")