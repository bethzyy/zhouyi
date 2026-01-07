"""
八字算命Web应用 - Flask后端API
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
import sys
from datetime import datetime
import logging

# 添加backend目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.bazi_calculator import BaziCalculator
from backend.llm_analyzer import LLMAnalyzer
from backend.guzhong_calculator import GuzhongCalculator

# 创建Flask应用
app = Flask(__name__,
            static_folder='static',
            template_folder='templates')

# 启用CORS支持
CORS(app)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


@app.route('/')
def index():
    """首页"""
    return render_template('index_chinese.html')


@app.route('/api/calculate', methods=['POST'])
def calculate_bazi():
    """
    八字计算API

    请求参数(JSON):
    {
        "year": 1990,
        "month": 5,
        "day": 15,
        "hour": 14,
        "minute": 30
    }

    返回数据(JSON):
    {
        "success": true,
        "bazi_data": {...},
        "analysis": "运势解读文本..."
    }
    """
    try:
        # 获取请求数据
        data = request.get_json()

        if not data:
            return jsonify({
                'success': False,
                'error': '请求数据为空'
            }), 400

        # 验证必需参数
        required_fields = ['year', 'month', 'day', 'hour']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'缺少必需参数: {field}'
                }), 400

        # 提取参数
        year = int(data['year'])
        month = int(data['month'])
        day = int(data['day'])
        hour = int(data['hour'])
        minute = int(data.get('minute', 0))
        is_lunar = data.get('is_lunar', False)  # 默认为公历
        gender = data.get('gender', 'male')  # 默认为男性,用于骨重计算

        # 验证日期合理性
        if not (1900 <= year <= 2100):
            return jsonify({
                'success': False,
                'error': '年份必须在1900-2100之间'
            }), 400

        if not (1 <= month <= 12):
            return jsonify({
                'success': False,
                'error': '月份必须在1-12之间'
            }), 400

        if not (1 <= day <= 31):
            return jsonify({
                'success': False,
                'error': '日期必须在1-31之间'
            }), 400

        if not (0 <= hour <= 23):
            return jsonify({
                'success': False,
                'error': '小时必须在0-23之间'
            }), 400

        if not (0 <= minute <= 59):
            return jsonify({
                'success': False,
                'error': '分钟必须在0-59之间'
            }), 400

        logger.info(f"收到八字计算请求: {year}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}")

        # 计算八字
        calculator = BaziCalculator()
        bazi_result = calculator.calculate(year, month, day, hour, minute)

        if not bazi_result['success']:
            return jsonify({
                'success': False,
                'error': bazi_result['error']
            }), 500

        logger.info(f"八字计算成功: {bazi_result['data']['bazi']}")

        # 计算骨重
        try:
            bazi = bazi_result['data']['bazi']
            guzhong_calculator = GuzhongCalculator()
            guzhong_result = guzhong_calculator.calculate(
                bazi['year'],  # 年柱
                bazi['month'],  # 月柱
                bazi['day'],   # 日柱
                bazi['hour'],  # 时柱
                gender         # 性别
            )

            if guzhong_result['success']:
                logger.info(f"骨重计算成功: {guzhong_result['data']['total_weight']}")
                bazi_result['data']['guzhong'] = guzhong_result['data']
            else:
                logger.warning(f"骨重计算失败: {guzhong_result.get('error', 'Unknown error')}")
                bazi_result['data']['guzhong'] = None

        except Exception as e:
            logger.error(f"骨重计算异常: {str(e)}")
            bazi_result['data']['guzhong'] = None

        # 生成运势解读
        try:
            analyzer = LLMAnalyzer()
            analysis_result = analyzer.analyze(bazi_result['data'])

            if not analysis_result['success']:
                return jsonify({
                    'success': False,
                    'error': analysis_result['error']
                }), 500

            logger.info("运势解读生成成功")

            # 返回完整结果
            return jsonify({
                'success': True,
                'bazi_data': bazi_result['data'],
                'analysis': analysis_result['data']['analysis'],
                'model': analysis_result['data']['model']
            })

        except Exception as e:
            logger.error(f"LLM分析失败: {str(e)}")
            return jsonify({
                'success': False,
                'error': f'运势解读失败: {str(e)}'
            }), 500

    except Exception as e:
        logger.error(f"请求处理失败: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'请求处理失败: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.now().isoformat(),
        'service': '八字算命API'
    })


@app.errorhandler(404)
def not_found(error):
    """404错误处理"""
    return jsonify({
        'success': False,
        'error': '请求的资源不存在'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """500错误处理"""
    return jsonify({
        'success': False,
        'error': '服务器内部错误'
    }), 500


if __name__ == '__main__':
    # 确保logs目录存在
    os.makedirs('logs', exist_ok=True)

    # 检查环境变量
    if not os.environ.get('ZHIPU_API_KEY'):
        logger.warning("警告: 环境变量 ZHIPU_API_KEY 未设置")
        print("=" * 60)
        print("错误: 请先设置环境变量 ZHIPU_API_KEY")
        print("Windows命令: set ZHIPU_API_KEY=your-api-key")
        print("Linux/Mac命令: export ZHIPU_API_KEY=your-api-key")
        print("=" * 60)
        sys.exit(1)

    # 启动应用
    logger.info("启动八字算命Web应用...")
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
