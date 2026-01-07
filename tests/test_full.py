"""
完整功能测试脚本
"""
import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(__file__))

from backend.bazi_calculator import BaziCalculator
from backend.llm_analyzer import LLMAnalyzer


def test_bazi_calculator():
    """测试八字计算"""
    print("=" * 60)
    print("测试1: 八字计算模块")
    print("=" * 60)

    calculator = BaziCalculator()
    result = calculator.calculate(1990, 5, 15, 14, 30)

    if result['success']:
        data = result['data']
        print("✓ 八字计算成功")
        print(f"  公历生日: {data['solar_birthday']}")
        print(f"  八字: {data['bazi']['year']} {data['bazi']['month']} {data['bazi']['day']} {data['bazi']['hour']}")
        print(f"  日主: {data['rizhu']}")
        print(f"  旺衰: {data['wangshuai']}")
        print(f"  喜用神: {data['yongshen']}")
        print(f"  忌神: {data['jishen']}")
        return data
    else:
        print(f"✗ 八字计算失败: {result['error']}")
        return None


def test_llm_analyzer(bazi_data):
    """测试LLM运势解读"""
    print("\n" + "=" * 60)
    print("测试2: LLM运势解读模块")
    print("=" * 60)

    try:
        analyzer = LLMAnalyzer()
        result = analyzer.analyze(bazi_data)

        if result['success']:
            print("✓ LLM分析成功")
            print(f"  使用模型: {result['data']['model']}")
            print(f"  分析长度: {len(result['data']['analysis'])} 字符")
            print("\n分析内容预览(前200字):")
            print("-" * 60)
            print(result['data']['analysis'][:200] + "...")
            print("-" * 60)
            return True
        else:
            print(f"✗ LLM分析失败: {result['error']}")
            return False
    except Exception as e:
        print(f"✗ LLM分析异常: {str(e)}")
        return False


def main():
    """主测试函数"""
    print("\n")
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 15 + "八字算命应用功能测试" + " " * 15 + "║")
    print("╚" + "═" * 58 + "╝")
    print()

    # 检查环境变量
    if not os.environ.get('ZHIPU_API_KEY'):
        print("✗ 错误: 环境变量 ZHIPU_API_KEY 未设置")
        print("  请先设置: set ZHIPU_API_KEY=your-api-key")
        return

    print("✓ 环境变量 ZHIPU_API_KEY 已设置")
    print()

    # 测试八字计算
    bazi_data = test_bazi_calculator()

    if not bazi_data:
        print("\n✗ 八字计算测试失败,跳过LLM测试")
        return

    # 测试LLM分析
    test_llm_analyzer(bazi_data)

    print("\n" + "=" * 60)
    print("测试完成!")
    print("=" * 60)


if __name__ == '__main__':
    main()
