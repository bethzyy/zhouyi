"""
调试骨重解析功能
"""

import sys
sys.path.insert(0, 'C:/D/CAIE_tool/MyAIProduct/zhouyi')

from backend.guzhong_calculator import GuzhongCalculator

# Test parsing
test_cases = [
    '一两二',
    '一两八',
    '七钱',
    '九钱',
    '五钱',
    '六钱',
]

print("Testing _parse_bone_weight method:")
print("=" * 60)

for bone_str in test_cases:
    result = GuzhongCalculator._parse_bone_weight(bone_str)
    print(f"Input: '{bone_str}' -> Output: {result}")

print("\n" + "=" * 60)
print("\nTesting _sum_bone_weight method:")
print("=" * 60)

# Test summation
test_bones = ['一两二', '七钱', '一两一', '九钱']
result = GuzhongCalculator._sum_bone_weight(test_bones)
print(f"Input: {test_bones}")
print(f"Output: {result}")
print(f"Expected: 1.2 + 0.7 + 1.1 + 0.9 = 3.9 (三两九钱)")

# Test full calculation
print("\n" + "=" * 60)
print("\nTesting full calculate method:")
print("=" * 60)

result = GuzhongCalculator.calculate('庚午', '辛巳', '庚辰', '癸未', 'male')
if result['success']:
    data = result['data']
    print(f"Year Bone: {data['year_bone']}")
    print(f"Month Bone: {data['month_bone']}")
    print(f"Day Bone: {data['day_bone']}")
    print(f"Hour Bone: {data['hour_bone']}")
    print(f"Total Weight: {data['total_weight']}")
    print(f"Rhyme: {data['rhyme']}")
else:
    print(f"Error: {result['error']}")
