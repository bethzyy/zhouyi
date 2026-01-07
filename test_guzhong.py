"""
测试骨重计算功能
"""

import requests
import json

def test_guzhong():
    """测试骨重计算API"""

    print("=" * 70)
    print("Testing Guzhong (Bone Weight) Calculation")
    print("=" * 70)

    # Test data
    test_cases = [
        {
            "name": "Male - Solar Calendar",
            "data": {
                "year": 1990,
                "month": 5,
                "day": 15,
                "hour": 14,
                "gender": "male",
                "is_lunar": False
            }
        },
        {
            "name": "Female - Solar Calendar",
            "data": {
                "year": 1990,
                "month": 5,
                "day": 15,
                "hour": 14,
                "gender": "female",
                "is_lunar": False
            }
        }
    ]

    for test_case in test_cases:
        print(f"\n{'=' * 70}")
        print(f"Test: {test_case['name']}")
        print(f"{'=' * 70}")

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

                    print(f"\n[SUCCESS] API call successful!")
                    print(f"\n[Bazi Info]")
                    print(f"  Year Pillar: {bazi_data['bazi']['year']}")
                    print(f"  Month Pillar: {bazi_data['bazi']['month']}")
                    print(f"  Day Pillar: {bazi_data['bazi']['day']}")
                    print(f"  Hour Pillar: {bazi_data['bazi']['hour']}")

                    # Check if guzhong data exists
                    if 'guzhong' in bazi_data and bazi_data['guzhong']:
                        guzhong = bazi_data['guzhong']
                        print(f"\n[Guzhong (Bone Weight)]")
                        print(f"  Year Bone: {guzhong['year_bone']}")
                        print(f"  Month Bone: {guzhong['month_bone']}")
                        print(f"  Day Bone: {guzhong['day_bone']}")
                        print(f"  Hour Bone: {guzhong['hour_bone']}")
                        print(f"  ---")
                        print(f"  Total Weight: {guzhong['total_weight']}")
                        print(f"  Gender: {guzhong['gender']}")
                        print(f"  Rhyme: {guzhong['rhyme']}")

                        print(f"\n✓ Guzhong calculation is WORKING!")
                    else:
                        print(f"\n✗ Guzhong data is MISSING!")
                        print(f"  Available keys: {list(bazi_data.keys())}")

                else:
                    print(f"\n[FAILED] {result.get('error', 'Unknown error')}")

            else:
                print(f"\n[HTTP ERROR] Status code: {response.status_code}")

        except requests.exceptions.ConnectionError:
            print(f"\n[CONNECTION ERROR] Cannot connect to server")
            print(f"  Please ensure Flask app is running: python app.py")
            break
        except Exception as e:
            print(f"\n[ERROR] {str(e)}")
            import traceback
            traceback.print_exc()

    print(f"\n{'=' * 70}")
    print("Test completed!")
    print(f"{'=' * 70}")

if __name__ == '__main__':
    test_guzhong()
