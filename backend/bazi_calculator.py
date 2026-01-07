"""
八字计算核心模块
使用lunar-python库进行精确的公历转农历和八字计算
"""

from lunar_python import Lunar, Solar
from datetime import datetime
from typing import Dict, List, Tuple


class BaziCalculator:
    """八字命理计算器"""

    # 天干列表
    TIANGAN = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']

    # 地支列表
    DIZHI = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥']

    # 十神关系
    SHISHEN_MAP = {
        '甲甲': '比肩', '甲乙': '劫财', '甲丙': '食神', '甲丁': '伤官', '甲戊': '偏财',
        '甲己': '正财', '甲庚': '七杀', '甲辛': '正官', '甲壬': '偏印', '甲癸': '正印',
        '乙甲': '劫财', '乙乙': '比肩', '乙丙': '伤官', '乙丁': '食神', '乙戊': '正财',
        '乙己': '偏财', '乙庚': '正官', '乙辛': '七杀', '乙壬': '正印', '乙癸': '偏印',
        '丙甲': '偏印', '丙乙': '正印', '丙丙': '比肩', '丙丁': '劫财', '丙戊': '食神',
        '丙己': '伤官', '丙庚': '偏财', '丙辛': '正财', '丙壬': '七杀', '丙癸': '正官',
        '丁甲': '正印', '丁乙': '偏印', '丁丙': '劫财', '丁丁': '比肩', '丁戊': '伤官',
        '丁己': '食神', '丁庚': '正财', '丁辛': '偏财', '丁壬': '正官', '丁癸': '七杀',
        '戊甲': '七杀', '戊乙': '正官', '戊丙': '偏印', '戊丁': '正印', '戊戊': '比肩',
        '戊己': '劫财', '戊庚': '食神', '戊辛': '伤官', '戊壬': '偏财', '戊癸': '正财',
        '己甲': '正官', '己乙': '七杀', '己丙': '正印', '己丁': '偏印', '己戊': '劫财',
        '己己': '比肩', '己庚': '伤官', '己辛': '食神', '己壬': '正财', '己癸': '偏财',
        '庚甲': '偏财', '庚乙': '正财', '庚丙': '七杀', '庚丁': '正官', '庚戊': '偏印',
        '庚己': '正印', '庚庚': '比肩', '庚辛': '劫财', '庚壬': '食神', '庚癸': '伤官',
        '辛甲': '正财', '辛乙': '偏财', '辛丙': '正官', '辛丁': '七杀', '辛戊': '正印',
        '辛己': '偏印', '辛庚': '劫财', '辛辛': '比肩', '辛壬': '伤官', '辛癸': '食神',
        '壬甲': '食神', '壬乙': '伤官', '壬丙': '偏财', '壬丁': '正财', '壬戊': '七杀',
        '壬己': '正官', '壬庚': '偏印', '壬辛': '正印', '壬壬': '比肩', '壬癸': '劫财',
        '癸甲': '伤官', '癸乙': '食神', '癸丙': '正财', '癸丁': '偏财', '癸戊': '正官',
        '癸己': '七杀', '癸庚': '正印', '癸辛': '偏印', '癸壬': '劫财', '癸癸': '比肩'
    }

    # 五行属性
    WUXING_MAP = {
        '甲': '木', '乙': '木', '丙': '火', '丁': '火', '戊': '土',
        '己': '土', '庚': '金', '辛': '金', '壬': '水', '癸': '水',
        '子': '水', '丑': '土', '寅': '木', '卯': '木', '辰': '土',
        '巳': '火', '午': '火', '未': '土', '申': '金', '酉': '金',
        '戌': '土', '亥': '水'
    }

    @staticmethod
    def calculate(year: int, month: int, day: int, hour: int, minute: int = 0, is_lunar: bool = False) -> Dict:
        """
        计算八字命盘

        Args:
            year: 年份 (1900-2100)
            month: 月份 (1-12)
            day: 日 (1-31)
            hour: 小时 (0-23)
            minute: 分钟 (0-59)
            is_lunar: 是否为农历 (False=公历, True=农历)

        Returns:
            包含八字信息的字典
        """
        try:
            if is_lunar:
                # 农历转八字
                lunar = Lunar.fromYmdHms(year, month, day, hour, minute, 0)
                solar = lunar.getSolar()
                input_type = "农历"
            else:
                # 公历转八字
                solar = Solar.fromYmdHms(year, month, day, hour, minute, 0)
                lunar = solar.getLunar()
                input_type = "公历"

            # 获取八字对象
            eight_char = lunar.getEightChar()

            # 获取八字四柱
            year_zhu = eight_char.getYear()  # 年柱
            month_zhu = eight_char.getMonth()  # 月柱
            day_zhu = eight_char.getDay()  # 日柱
            hour_zhu = eight_char.getTime()  # 时柱

            # 提取天干地支
            nian_gan, nian_zhi = year_zhu[0], year_zhu[1]
            yue_gan, yue_zhi = month_zhu[0], month_zhu[1]
            ri_gan, ri_zhi = day_zhu[0], day_zhu[1]
            shi_gan, shi_zhi = hour_zhu[0], hour_zhu[1]

            # 日主(日干)
            rizu = ri_gan

            # 计算十神配置
            shishen = BaziCalculator._calculate_shishen(rizu, [
                nian_gan, yue_gan, ri_gan, shi_gan
            ])

            # 判断旺衰
            wangshuai = BaziCalculator._calculate_wangshuai(
                rizu, [nian_gan, yue_gan, ri_gan, shi_gan],
                [nian_zhi, yue_zhi, ri_zhi, shi_zhi]
            )

            # 计算喜用神和忌神
            yongshen, jishen = BaziCalculator._calculate_yongshen(
                rizu, wangshuai, [nian_gan, yue_gan, ri_gan, shi_gan]
            )

            # 获取当前运势信息
            current_year = datetime.now().year
            current_month = datetime.now().month
            current_day = datetime.now().day

            return {
                'success': True,
                'data': {
                    'input_type': input_type,
                    'solar_birthday': f'{solar.getYear()}-{solar.getMonth():02d}-{solar.getDay():02d} {solar.getHour():02d}:{minute:02d}',
                    'lunar_birthday': lunar.toString(),
                    'bazi': {
                        'year': f'{nian_gan}{nian_zhi}',
                        'month': f'{yue_gan}{yue_zhi}',
                        'day': f'{ri_gan}{ri_zhi}',
                        'hour': f'{shi_gan}{shi_zhi}'
                    },
                    'rizhu': rizu,
                    'shishen': shishen,
                    'wangshuai': wangshuai,
                    'yongshen': yongshen,
                    'jishen': jishen,
                    'wuxing': {
                        'year': f'{nian_gan}({BaziCalculator.WUXING_MAP[nian_gan]}){nian_zhi}({BaziCalculator.WUXING_MAP[nian_zhi]})',
                        'month': f'{yue_gan}({BaziCalculator.WUXING_MAP[yue_gan]}){yue_zhi}({BaziCalculator.WUXING_MAP[yue_zhi]})',
                        'day': f'{ri_gan}({BaziCalculator.WUXING_MAP[ri_gan]}){ri_zhi}({BaziCalculator.WUXING_MAP[ri_zhi]})',
                        'hour': f'{shi_gan}({BaziCalculator.WUXING_MAP[shi_gan]}){shi_zhi}({BaziCalculator.WUXING_MAP[shi_zhi]})'
                    },
                    'current_fortune': {
                        'liunian': current_year,
                        'liuyue': current_month,
                        'liuri': current_day
                    }
                }
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'八字计算失败: {str(e)}'
            }

    @staticmethod
    def _calculate_shishen(rizu: str, ganzhi: List[str]) -> Dict[str, str]:
        """
        计算十神配置

        Args:
            rizu: 日主(日干)
            ganzhi: 四柱天干列表 [年干, 月干, 日干, 时干]

        Returns:
            十神配置字典
        """
        shishen = {}
        positions = ['year', 'month', 'day', 'hour']

        for i, gan in enumerate(ganzhi):
            key = f'{rizu}{gan}'
            shishen[positions[i]] = BaziCalculator.SHISHEN_MAP.get(key, '未知')

        return shishen

    @staticmethod
    def _calculate_wangshuai(rizu: str, gan_list: List[str], zhi_list: List[str]) -> str:
        """
        判断日主旺衰(简化版)

        Args:
            rizu: 日主
            gan_list: 四柱天干
            zhi_list: 四柱地支

        Returns:
            旺衰程度
        """
        # 简化版旺衰判断:统计同五行数量
        rizu_wuxing = BaziCalculator.WUXING_MAP[rizu]

        # 统计帮身力量(同五行)
        strength = 0
        for gan in gan_list:
            if BaziCalculator.WUXING_MAP[gan] == rizu_wuxing:
                strength += 2

        # 月支影响权重更大
        yuezhi_wuxing = BaziCalculator.WUXING_MAP[zhi_list[1]]
        if yuezhi_wuxing == rizu_wuxing:
            strength += 3

        # 判断旺衰
        if strength >= 5:
            return '身旺'
        elif strength >= 2:
            return '中和'
        else:
            return '身弱'

    @staticmethod
    def _calculate_yongshen(rizu: str, wangshuai: str, gan_list: List[str]) -> Tuple[str, str]:
        """
        计算喜用神和忌神(简化版)

        Args:
            rizu: 日主
            wangshuai: 旺衰程度
            gan_list: 四柱天干

        Returns:
            (喜用神, 忌神)
        """
        rizu_wuxing = BaziCalculator.WUXING_MAP[rizu]

        if wangshuai == '身旺':
            # 身旺喜克泄耗,忌生扶
            ke_map = {'木': '金', '火': '水', '土': '木', '金': '火', '水': '土'}
            yongshen_wuxing = ke_map[rizu_wuxing]
            jishen_wuxing = rizu_wuxing
        elif wangshuai == '身弱':
            # 身弱喜生扶,忌克泄耗
            sheng_map = {'木': '水', '火': '木', '土': '火', '金': '土', '水': '金'}
            yongshen_wuxing = sheng_map[rizu_wuxing]
            jishen_wuxing = ke_map = {'木': '金', '火': '水', '土': '木', '金': '火', '水': '土'}[rizu_wuxing]
        else:
            # 中和,取平衡
            yongshen_wuxing = rizu_wuxing
            jishen_wuxing = rizu_wuxing

        # 找到对应天干
        yongshen_candidates = [gan for gan in gan_list if BaziCalculator.WUXING_MAP[gan] == yongshen_wuxing]
        jishen_candidates = [gan for gan in gan_list if BaziCalculator.WUXING_MAP[gan] == jishen_wuxing]

        yongshen = yongshen_candidates[0] if yongshen_candidates else '未定'
        jishen = jishen_candidates[0] if jishen_candidates else '无'

        return f'{yongshen}({yongshen_wuxing})', f'{jishen}({jishen_wuxing})'


if __name__ == '__main__':
    # 测试代码
    calculator = BaziCalculator()
    result = calculator.calculate(1990, 5, 15, 14, 30)

    if result['success']:
        data = result['data']
        print("八字命盘计算结果:")
        print(f"公历生日: {data['solar_birthday']}")
        print(f"农历生日: {data['lunar_birthday']}")
        print(f"八字: {data['bazi']['year']} {data['bazi']['month']} {data['bazi']['day']} {data['bazi']['hour']}")
        print(f"日主: {data['rizhu']}")
        print(f"旺衰: {data['wangshuai']}")
        print(f"喜用神: {data['yongshen']}")
        print(f"忌神: {data['jishen']}")
        print(f"十神: {data['shishen']}")
    else:
        print(f"错误: {result['error']}")
