"""
日志查看工具
用于查看和分析AI调用日志
"""

import json
import os
from datetime import datetime


def view_ai_logs(log_file='logs/ai_calls.log', limit=10):
    """
    查看最近的AI调用日志

    Args:
        log_file: 日志文件路径
        limit: 显示最近多少条记录
    """
    if not os.path.exists(log_file):
        print(f"日志文件不存在: {log_file}")
        return

    print("=" * 80)
    print(f"AI调用日志 - 最近{limit}条记录")
    print("=" * 80)
    print()

    records = []
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                record = json.loads(line.strip())
                records.append(record)
            except json.JSONDecodeError:
                continue

    # 按时间倒序排列
    records.reverse()

    # 显示最近的记录
    for i, record in enumerate(records[:limit], 1):
        metadata = record['metadata']
        response = record['response']
        output = record['output']

        print(f"[{i}] 调用ID: {metadata['call_id']}")
        print(f"    时间: {metadata['timestamp']}")
        print(f"    模型: {metadata['model']}")
        print(f"    输入: {metadata['input_data']}")
        print(f"    Token使用: {response['usage']['output_tokens']} / {response['usage']['total_tokens']}")
        print(f"    输出长度: {len(output)} 字符")
        print(f"    输出预览: {output[:100]}...")
        print()


def view_app_logs(log_file='logs/app.log', limit=20):
    """
    查看应用日志

    Args:
        log_file: 日志文件路径
        limit: 显示最近多少行
    """
    if not os.path.exists(log_file):
        print(f"日志文件不存在: {log_file}")
        return

    print("=" * 80)
    print(f"应用日志 - 最近{limit}行")
    print("=" * 80)
    print()

    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # 显示最近的行
    for line in lines[-limit:]:
        print(line.strip())


def show_log_summary():
    """显示日志摘要"""
    print("=" * 80)
    print("日志文件摘要")
    print("=" * 80)
    print()

    # AI调用日志
    ai_log_file = 'logs/ai_calls.log'
    if os.path.exists(ai_log_file):
        call_count = 0
        total_tokens = 0
        with open(ai_log_file, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    record = json.loads(line.strip())
                    call_count += 1
                    total_tokens += record['response']['usage']['total_tokens']
                except:
                    continue

        print(f"AI调用日志: {ai_log_file}")
        print(f"  总调用次数: {call_count}")
        print(f"  总Token数: {total_tokens}")
        print(f"  平均Token/调用: {total_tokens // call_count if call_count > 0 else 0}")
        print()

    # 应用日志
    app_log_file = 'logs/app.log'
    if os.path.exists(app_log_file):
        with open(app_log_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        print(f"应用日志: {app_log_file}")
        print(f"  总行数: {len(lines)}")
        print()


if __name__ == '__main__':
    import sys

    print()
    print("╔" + "═" * 78 + "╗")
    print("║" + " " * 20 + "八字算命应用 - 日志查看工具" + " " * 24 + "║")
    print("╚" + "═" * 78 + "╝")
    print()

    # 显示摘要
    show_log_summary()

    # 查看AI调用日志
    if len(sys.argv) > 1:
        limit = int(sys.argv[1])
    else:
        limit = 5

    print()
    view_ai_logs(limit=limit)

    print()
    print("=" * 80)
    print("提示:")
    print("  - 修改显示数量: python view_logs.py 10")
    print("  - 查看完整日志: cat logs/ai_calls.log")
    print("  - 查看应用日志: cat logs/app.log")
    print("=" * 80)
