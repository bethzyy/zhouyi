"""
测试阴历阳历功能 - 简化版(输出到文件)
"""

import requests
import json
import sys

def test_lunar_solar():
    """测试阴历和阳历输入"""

    results = []

    results.append("=" * 70)
    results.append("Bazi Fortune System - Lunar/Solar Calendar Test")
    results.append("=" * 70)

    # Test data
    test_cases = [
        {
            "name": "Solar Calendar Input (Gregorian)",
            "data": {
                "year": 1990,
                "month": 5,
                "day": 15,
                "hour": 14,
                "minute": 30,
                "is_lunar": False
            }
        }
    ]

    for test_case in test_cases:
        results.append(f"\n{'=' * 70}")
        results.append(f"Test: {test_case['name']}")
        results.append(f"{'=' * 70}")

        try:
            response = requests.post(
                'http://localhost:5000/api/calculate',
                json=test_case['data'],
                headers={'Content-Type': 'application/json'}
            )

            if response.status_code == 200:
                result = response.json()

                if result['success']:
                    bazi_data = result['bazi_data']

                    results.append(f"\n[SUCCESS] Calculation completed!")
                    results.append(f"\n[Basic Info]")
                    results.append(f"  Input Type: {bazi_data['input_type']}")
                    results.append(f"  Solar Birthday: {bazi_data['solar_birthday']}")
                    results.append(f"  Lunar Birthday: {bazi_data['lunar_birthday']}")

                    results.append(f"\n[Bazi Four Pillars]")
                    bazi = bazi_data['bazi']
                    results.append(f"  Year Pillar: {bazi['year']}")
                    results.append(f"  Month Pillar: {bazi['month']}")
                    results.append(f"  Day Pillar: {bazi['day']}")
                    results.append(f"  Hour Pillar: {bazi['hour']}")

                    results.append(f"\n[Fortune Analysis]")
                    results.append(f"  Day Master: {bazi_data['rizhu']}")
                    results.append(f"  Strength: {bazi_data['wangshuai']}")
                    results.append(f"  Favorable Elements: {bazi_data['yongshen']}")
                    results.append(f"  Unfavorable Elements: {bazi_data['jishen']}")

                    results.append(f"\n[Five Elements]")
                    wuxing = bazi_data['wuxing']
                    results.append(f"  Year: {wuxing['year']}")
                    results.append(f"  Month: {wuxing['month']}")
                    results.append(f"  Day: {wuxing['day']}")
                    results.append(f"  Hour: {wuxing['hour']}")

                    results.append(f"\n[AI Analysis]")
                    results.append(f"  Model: {result.get('model', 'unknown')}")
                    analysis = result['analysis']
                    preview = analysis[:300] + "..." if len(analysis) > 300 else analysis
                    results.append(f"  Preview: {preview}")

                else:
                    results.append(f"\n[FAILED] {result.get('error', 'Unknown error')}")

            else:
                results.append(f"\n[HTTP ERROR] Status code: {response.status_code}")

        except requests.exceptions.ConnectionError:
            results.append(f"\n[CONNECTION ERROR] Cannot connect to server")
            results.append(f"  Please ensure Flask app is running: python app.py")
            break
        except Exception as e:
            results.append(f"\n[ERROR] {str(e)}")

    results.append(f"\n{'=' * 70}")
    results.append("Test completed!")
    results.append(f"{'=' * 70}")

    # Write to file
    with open('test_results.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(results))

    # Also print to console (without special characters)
    print("Test completed!")
    print("Results saved to: test_results.txt")
    print('\n'.join(results))

if __name__ == '__main__':
    test_lunar_solar()
