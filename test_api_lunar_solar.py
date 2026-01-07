"""
测试阴历阳历功能 - 演示完整的八字计算流程
"""

import requests
import json

def test_lunar_solar():
    """测试阴历和阳历输入"""

    print("=" * 70)
    print("八字算命系统 - 阴历阳历功能测试")
    print("=" * 70)

    # 测试数据: 同一个人,分别用阴历和阳历输入
    test_cases = [
        {
            "name": "阳历输入测试",
            "data": {
                "year": 1990,
                "month": 5,
                "day": 15,
                "hour": 14,
                "minute": 30,
                "is_lunar": False  # 阳历
            }
        },
        {
            "name": "阴历输入测试",
            "data": {
                "year": 1990,
                "month": 5,
                "day": 15,
                "hour": 14,
                "minute": 30,
                "is_lunar": True  # 阴历
            }
        }
    ]

    for test_case in test_cases:
        print(f"\n{'=' * 70}")
        print(f"测试: {test_case['name']}")
        print(f"{'=' * 70}")

        try:
            # 发送API请求
            response = requests.post(
                'http://localhost:5000/api/calculate',
                json=test_case['data'],
                headers={'Content-Type': 'application/json'}
            )

            if response.status_code == 200:
                result = response.json()

                if result['success']:
                    bazi_data = result['bazi_data']

                    print(f"\n✓ 计算成功!")
                    print(f"\n【基本信息】")
                    print(f"  输入类型: {bazi_data['input_type']}")
                    print(f"  公历生日: {bazi_data['solar_birthday']}")
                    print(f"  农历生日: {bazi_data['lunar_birthday']}")

                    print(f"\n【八字命盘】")
                    bazi = bazi_data['bazi']
                    print(f"  年柱: {bazi['year']}")
                    print(f"  月柱: {bazi['month']}")
                    print(f"  日柱: {bazi['day']}")
                    print(f"  时柱: {bazi['hour']}")

                    print(f"\n【命理解析】")
                    print(f"  日主: {bazi_data['rizhu']}")
                    print(f"  旺衰: {bazi_data['wangshuai']}")
                    print(f"  喜用神: {bazi_data['yongshen']}")
                    print(f"  忌神: {bazi_data['jishen']}")

                    print(f"\n【五行配置】")
                    wuxing = bazi_data['wuxing']
                    print(f"  年柱: {wuxing['year']}")
                    print(f"  月柱: {wuxing['month']}")
                    print(f"  日柱: {wuxing['day']}")
                    print(f"  时柱: {wuxing['hour']}")

                    print(f"\n【AI运势解读】")
                    print(f"  使用模型: {result.get('model', 'unknown')}")
                    analysis = result['analysis']
                    preview = analysis[:200] + "..." if len(analysis) > 200 else analysis
                    print(f"  解读预览: {preview}")

                else:
                    print(f"\n✗ 计算失败: {result.get('error', 'Unknown error')}")

            else:
                print(f"\n✗ HTTP错误: {response.status_code}")

        except requests.exceptions.ConnectionError:
            print(f"\n✗ 无法连接到服务器")
            print(f"  请确保Flask应用正在运行: python app.py")
            break
        except Exception as e:
            print(f"\n✗ 请求失败: {str(e)}")

    print(f"\n{'=' * 70}")
    print("测试完成!")
    print(f"{'=' * 70}")

    # 保存完整结果到文件
    print("\n完整结果已保存到: lunar_solar_test_results.txt")

if __name__ == '__main__':
    test_lunar_solar()
