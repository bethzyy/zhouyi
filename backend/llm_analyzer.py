"""
LLM运势解读模块
使用Anthropic SDK调用智谱AI GLM模型生成八字运势解读
"""

import os
import logging
import json
from datetime import datetime
from anthropic import Anthropic
from typing import Dict


# 配置日志
logger = logging.getLogger(__name__)


class LLMAnalyzer:
    """基于LLM的八字运势分析器"""

    def __init__(self, log_dir='logs'):
        """初始化LLM客户端"""
        # 从环境变量读取API Key
        api_key = os.environ.get('ZHIPU_API_KEY')
        if not api_key:
            raise ValueError("环境变量 ZHIPU_API_KEY 未设置")

        # 使用智谱AI的Anthropic兼容端点
        self.client = Anthropic(
            api_key=api_key,
            base_url="https://open.bigmodel.cn/api/anthropic"
        )

        # 使用GLM-4.6模型
        self.model = "glm-4.6"

        # 提示词模板路径
        self.prompt_template_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            'prompts',
            'bazi_analysis_prompt.txt'
        )

        # 日志目录
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)

        # AI调用日志文件
        self.ai_log_file = os.path.join(self.log_dir, 'ai_calls.log')

    def analyze(self, bazi_data: Dict) -> Dict:
        """
        生成八字运势解读

        Args:
            bazi_data: 八字计算结果数据

        Returns:
            包含运势解读的字典
        """
        try:
            # 构造提示词
            prompt = self._build_prompt(bazi_data)

            # 记录调用开始
            call_id = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
            logger.info(f"AI调用开始 [{call_id}]")

            # 记录输入元数据
            metadata = {
                'call_id': call_id,
                'timestamp': datetime.now().isoformat(),
                'model': self.model,
                'max_tokens': 4096,
                'temperature': 0.7,
                'input_data': {
                    'solar_birthday': bazi_data.get('solar_birthday'),
                    'bazi': bazi_data.get('bazi'),
                    'rizhu': bazi_data.get('rizhu'),
                    'wangshuai': bazi_data.get('wangshuai'),
                    'yongshen': bazi_data.get('yongshen'),
                    'jishen': bazi_data.get('jishen')
                }
            }

            # 调用LLM
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                temperature=0.7,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            # 提取回复内容
            analysis = response.content[0].text

            # 记录完整的AI调用日志
            self._log_ai_call(metadata, prompt, response, analysis)

            logger.info(f"AI调用成功 [{call_id}], 输出长度: {len(analysis)} 字符")

            return {
                'success': True,
                'data': {
                    'analysis': analysis,
                    'model': self.model
                }
            }

        except Exception as e:
            logger.error(f'LLM分析失败: {str(e)}', exc_info=True)
            return {
                'success': False,
                'error': f'LLM分析失败: {str(e)}'
            }

    def _build_prompt(self, bazi_data: Dict) -> str:
        """
        从模板文件构造LLM提示词

        Args:
            bazi_data: 八字数据

        Returns:
            完整的提示词字符串
        """
        # 读取提示词模板
        try:
            with open(self.prompt_template_path, 'r', encoding='utf-8') as f:
                prompt_template = f.read()
        except FileNotFoundError:
            logger.error(f"提示词模板文件未找到: {self.prompt_template_path}")
            # 使用默认提示词
            prompt_template = self._get_default_prompt()

        # 提取关键信息
        bazi = bazi_data['bazi']
        rizu = bazi_data['rizhu']
        shishen = bazi_data['shishen']
        wangshuai = bazi_data['wangshuai']
        yongshen = bazi_data['yongshen']
        jishen = bazi_data['jishen']
        wuxing = bazi_data['wuxing']
        fortune = bazi_data['current_fortune']

        # 填充模板
        format_params = {
            'year_zhu': bazi['year'],
            'month_zhu': bazi['month'],
            'day_zhu': bazi['day'],
            'hour_zhu': bazi['hour'],
            'rizhu': rizu,
            'shishen_year': shishen['year'],
            'shishen_month': shishen['month'],
            'shishen_day': shishen['day'],
            'shishen_hour': shishen['hour'],
            'wangshuai': wangshuai,
            'yongshen': yongshen,
            'jishen': jishen,
            'wuxing_year': wuxing['year'],
            'wuxing_month': wuxing['month'],
            'wuxing_day': wuxing['day'],
            'wuxing_hour': wuxing['hour'],
            'liunian': fortune['liunian'],
            'liuyue': fortune['liuyue'],
            'liuri': fortune['liuri']
        }
        prompt = prompt_template.format(**format_params)

        return prompt

    def _get_default_prompt(self) -> str:
        """获取默认提示词(备用)"""
        return """你是一位精通八字命理与周易的资深命理师。

请根据以下精确的命理数据生成分析报告:

【用户命盘数据】
* 八字四柱: {year_zhu} {month_zhu} {day_zhu} {hour_zhu}
* 日主: {rizhu}
* 十神: 年柱({shishen_year}) 月柱({shishen_month}) 日柱({shishen_day}) 时柱({shishen_hour})
* 旺衰: {wangshuai}
* 喜用神: {yongshen}
* 忌神: {jishen}

【请生成以下内容】

1. 命格总览(用通俗语言概括命局特点、性格特征、人生格局)
2. 近期运势分析
   - 当年运势({liunian}年): 事业、财运、感情、健康等方面
   - 当季运势: 季节性运势变化
   - 当月运势({liuyue}月): 本月重点注意事项
   - 当天运势({liuri}日): 今日宜忌
3. 重要提醒
   - 必须包含"仅供参考"的免责声明
   - 提供积极正向的生活建议

请生成专业、准确、积极正向的八字命理解读报告。"""

    def _log_ai_call(self, metadata: Dict, prompt: str, response, output: str):
        """
        记录完整的AI调用日志

        Args:
            metadata: 调用元数据
            prompt: 输入提示词
            response: AI响应对象
            output: 输出文本
        """
        try:
            log_entry = {
                'metadata': metadata,
                'prompt': prompt,
                'response': {
                    'id': getattr(response, 'id', 'N/A'),
                    'model': response.model,
                    'type': response.type,
                    'role': response.role,
                    'stop_reason': response.stop_reason,
                    'stop_sequence': response.stop_sequence,
                    'usage': {
                        'input_tokens': response.usage.input_tokens,
                        'output_tokens': response.usage.output_tokens,
                        'total_tokens': response.usage.input_tokens + response.usage.output_tokens
                    }
                },
                'output': output
            }

            # 写入日志文件(JSON格式,每行一个调用记录)
            with open(self.ai_log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')

            logger.info(f"AI调用日志已记录到: {self.ai_log_file}")

        except Exception as e:
            logger.error(f"记录AI调用日志失败: {str(e)}", exc_info=True)


if __name__ == '__main__':
    # 配置日志
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # 测试代码
    test_data = {
        'bazi': {
            'year': '庚午',
            'month': '己丑',
            'day': '甲寅',
            'hour': '壬申'
        },
        'rizhu': '甲',
        'shishen': {
            'year': '正官',
            'month': '正财',
            'day': '比肩',
            'hour': '偏印'
        },
        'wangshuai': '中和',
        'yongshen': '庚(金)',
        'jishen': '无',
        'wuxing': {
            'year': '庚(金)午(火)',
            'month': '己(土)丑(土)',
            'day': '甲(木)寅(木)',
            'hour': '壬(水)申(金)'
        },
        'current_fortune': {
            'liunian': 2025,
            'liuyue': 1,
            'liuri': 7
        },
        'solar_birthday': '1990-05-15 14:30'
    }

    analyzer = LLMAnalyzer()
    result = analyzer.analyze(test_data)

    if result['success']:
        print("=" * 60)
        print("八字运势解读报告")
        print("=" * 60)
        print(result['data']['analysis'])
        print("=" * 60)
    else:
        print(f"错误: {result['error']}")
