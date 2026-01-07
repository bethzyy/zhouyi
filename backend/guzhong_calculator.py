"""
骨重计算模块
根据八字四柱计算袁天罡骨重
"""

from typing import Dict


class GuzhongCalculator:
    """骨重计算器"""

    # 男命骨重歌诀
    MALE_BONE = {
        '甲子': '一两二', '乙丑': '一两八', '丙寅': '七钱', '丁卯': '一两一',
        '戊辰': '九钱', '己巳': '六钱', '庚午': '一两七', '辛未': '六钱',
        '壬申': '九钱', '癸酉': '一两八', '甲戌': '五钱', '乙亥': '一两五',
        '丙子': '一两六', '丁丑': '六钱', '戊寅': '八钱', '己卯': '一两八',
        '庚辰': '一两二', '辛巳': '七钱', '壬午': '五钱', '癸未': '一两四',
        '甲申': '五钱', '乙酉': '一两五', '丙戌': '六钱', '丁亥': '一两八',
        '戊子': '一两三', '己丑': '七钱', '庚寅': '一两二', '辛卯': '一两二',
        '壬辰': '一两一', '癸巳': '七钱', '甲午': '一两一', '乙未': '八钱',
        '丙申': '九钱', '丁酉': '一两六', '戊戌': '一两五', '己亥': '一两八',
        '庚子': '九钱', '辛丑': '一两六', '壬寅': '九钱', '癸卯': '一两八',
        '甲辰': '一两九', '乙巳': '五钱', '丙午': '七钱', '丁未': '一两三',
        '戊申': '一两二', '己酉': '一两七', '庚戌': '一两二', '辛亥': '一两七',
        '壬子': '一两六', '癸丑': '七钱', '甲寅': '一两二', '乙卯': '七钱',
        '丙辰': '一两八', '丁巳': '九钱', '戊午': '一两五', '己未': '一两三',
        '庚申': '一两二', '辛酉': '一两三', '壬戌': '一两五', '癸亥': '九钱'
    }

    # 女命骨重歌诀
    FEMALE_BONE = {
        '甲子': '一两二', '乙丑': '七钱', '丙寅': '九钱', '丁卯': '一两一',
        '戊辰': '一两一', '己巳': '七钱', '庚午': '九钱', '辛未': '一两一',
        '壬申': '九钱', '癸酉': '一两四', '甲戌': '九钱', '乙亥': '一两六',
        '丙子': '一两五', '丁丑': '七钱', '戊寅': '八钱', '己卯': '一两九',
        '庚辰': '一两二', '辛巳': '七钱', '壬午': '一两三', '癸未': '九钱',
        '甲申': '一两四', '乙酉': '一两五', '丙戌': '一两四', '丁亥': '一两三',
        '戊子': '一两三', '己丑': '七钱', '庚寅': '九钱', '辛卯': '一两五',
        '壬辰': '一两四', '癸巳': '九钱', '甲午': '一两五', '乙未': '九钱',
        '丙申': '一两四', '丁酉': '一两二', '戊戌': '一两五', '己亥': '九钱',
        '庚子': '一两六', '辛丑': '七钱', '壬寅': '一两三', '癸卯': '一两二',
        '甲辰': '一两四', '乙巳': '九钱', '丙午': '一两五', '丁未': '一两三',
        '戊申': '一两二', '己酉': '一两七', '庚戌': '一两四', '辛亥': '一两七',
        '壬子': '一两五', '癸丑': '七钱', '甲寅': '一两三', '乙卯': '九钱',
        '丙辰': '一两四', '丁巳': '九钱', '戊午': '一两五', '己未': '一两三',
        '庚申': '一两三', '辛酉': '一两四', '壬戌': '一两五', '癸亥': '九钱'
    }

    @staticmethod
    def calculate(year_zhu: str, month_zhu: str, day_zhu: str, hour_zhu: str, gender: str = 'male') -> Dict:
        """
        计算骨重

        Args:
            year_zhu: 年柱 (如 '甲子')
            month_zhu: 月柱 (如 '丙寅')
            day_zhu: 日柱 (如 '戊辰')
            hour_zhu: 时柱 (如 '庚午')
            gender: 性别 ('male' 或 'female')

        Returns:
            包含骨重信息的字典
        """
        try:
            # 选择骨重表
            bone_table = GuzhongCalculator.FEMALE_BONE if gender == 'female' else GuzhongCalculator.MALE_BONE

            # 计算四柱骨重
            year_bone = bone_table.get(year_zhu, '未知')
            month_bone = bone_table.get(month_zhu, '未知')
            day_bone = bone_table.get(day_zhu, '未知')
            hour_bone = bone_table.get(hour_zhu, '未知')

            # 计算总骨重
            total_weight = GuzhongCalculator._sum_bone_weight(
                [year_bone, month_bone, day_bone, hour_bone]
            )

            # 获取骨重歌诀
            rhyme = GuzhongCalculator._get_rhyme(total_weight, gender)

            return {
                'success': True,
                'data': {
                    'year_bone': f'{year_zhu}: {year_bone}',
                    'month_bone': f'{month_zhu}: {month_bone}',
                    'day_bone': f'{day_zhu}: {day_bone}',
                    'hour_bone': f'{hour_zhu}: {hour_bone}',
                    'total_weight': total_weight,
                    'rhyme': rhyme,
                    'gender': gender
                }
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'骨重计算失败: {str(e)}'
            }

    @staticmethod
    def _sum_bone_weight(bones: list) -> str:
        """
        汇总四柱骨重

        Args:
            bones: 四柱骨重列表

        Returns:
            总骨重字符串
        """
        total = 0.0
        for bone in bones:
            weight = GuzhongCalculator._parse_bone_weight(bone)
            total += weight

        # 转换为两钱分格式
        liang = int(total)
        qian = int((total - liang) * 10)
        fen = int(((total - liang) * 10 - qian) * 10)

        if fen > 0:
            return f'{liang}两{qian}钱{fen}分'
        elif qian > 0:
            return f'{liang}两{qian}钱'
        else:
            return f'{liang}两'

    @staticmethod
    def _parse_bone_weight(bone_str: str) -> float:
        """
        解析骨重字符串为数值

        Args:
            bone_str: 骨重字符串 (如 '一两二', '七钱', '一两')

        Returns:
            骨重数值 (单位: 两)
        """
        if '未知' in bone_str:
            return 0.0

        try:
            # 中文数字映射
            num_map = {
                '一': 1, '二': 2, '三': 3, '四': 4, '五': 5,
                '六': 6, '七': 7, '八': 8, '九': 9,
                '十': 10, '壹': 1, '贰': 2, '叁': 3, '肆': 4,
                '伍': 5, '陆': 6, '柒': 7, '捌': 8, '玖': 9,
                '拾': 10
            }

            # 检查单位
            if '两' in bone_str:
                # 去掉"两"字
                bone_str = bone_str.replace('两', '')

                # 检查是否有"钱"字 (如 "一两二钱")
                if '钱' in bone_str:
                    parts = bone_str.split('钱')
                    # 第一部分是两数
                    liang_str = parts[0]
                    # 第二部分是钱数
                    qian_str = parts[1] if len(parts) > 1 else '0'

                    # 转换两
                    liang = num_map.get(liang_str, 0) if liang_str else 0

                    # 转换钱
                    qian = num_map.get(qian_str, 0) if qian_str else 0

                    return liang + qian / 10.0
                else:
                    # 直接是两数 (如 "一两")
                    # 可能是 "一" 或 "一二" (表示1两2钱)
                    if len(bone_str) == 1:
                        # "一" = 1两
                        return num_map.get(bone_str, 0)
                    elif len(bone_str) == 2:
                        # "一二" = 1两2钱
                        return num_map.get(bone_str[0], 0) + num_map.get(bone_str[1], 0) / 10.0
                    else:
                        return 0.0

            elif '钱' in bone_str:
                # 只有钱数 (如 "七钱")
                qian_str = bone_str.replace('钱', '')
                qian = num_map.get(qian_str, 0)
                return qian / 10.0

            elif '分' in bone_str:
                # 只有分数 (如 "五分")
                fen_str = bone_str.replace('分', '')
                fen = num_map.get(fen_str, 0)
                return fen / 100.0

            else:
                return 0.0

        except:
            return 0.0

    @staticmethod
    def _get_rhyme(total_weight: str, gender: str) -> str:
        """
        获取骨重歌诀

        Args:
            total_weight: 总骨重
            gender: 性别

        Returns:
            歌诀文本
        """
        # 简化版歌诀
        rhymes = {
            '2两': '骨轻多漂泊，一生劳碌多奔波。',
            '3两': '早年辛苦中年福，晚年享乐福满堂。',
            '4两': '名利双收显赫人，一生富贵享荣华。',
            '5两': '文武双全显英豪，功名利禄福滔滔。',
            '6两': '官职高升名声扬，一生富贵显荣光。',
            '7两': '此命生来福气多，文武双全显英豪。',
            '8两': '此命生来福禄全，功名利禄显双全。'
        }

        weight_value = float(total_weight.replace('两', '.').replace('钱', '').replace('分', ''))
        key = f'{int(weight_value)}两'

        return rhymes.get(key, '命运需靠自己把握,努力创造美好人生。')


if __name__ == '__main__':
    # 测试代码
    result = GuzhongCalculator.calculate('甲子', '丙寅', '戊辰', '庚午', 'male')
    if result['success']:
        data = result['data']
        print("骨重计算结果:")
        print(f"年柱: {data['year_bone']}")
        print(f"月柱: {data['month_bone']}")
        print(f"日柱: {data['day_bone']}")
        print(f"时柱: {data['hour_bone']}")
        print(f"总骨重: {data['total_weight']}")
        print(f"歌诀: {data['rhyme']}")
    else:
        print(f"错误: {result['error']}")
