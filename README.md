# 八字算命Web应用

基于周易八字与AI技术的命理分析Web应用

## 功能特点

- ✨ 精确的八字四柱计算(使用lunar-python库)
- 🔮 智能运势解读(使用智谱AI GLM-4.6模型)
- 🎨 美观的响应式Web界面
- 🌐 支持移动端和桌面端访问
- 🚀 基于Flask的轻量级后端
- 🔒 安全的API Key管理(通过环境变量)

## 技术栈

### 后端
- Python 3.8+
- Flask 3.0 (Web框架)
- flask-cors (跨域支持)
- anthropic SDK (AI模型调用)
- lunar-python (八字计算)

### 前端
- HTML5 + CSS3 + JavaScript
- 响应式设计
- 渐进式UI交互

## 安装步骤

### 1. 克隆或下载项目

```bash
cd C:\D\CAIE_tool\MyAIProduct\zhouyi
```

### 2. 设置环境变量

**Windows (命令提示符):**
```cmd
set ZHIPU_API_KEY=your-api-key
```

**Windows (PowerShell):**
```powershell
$env:ZHIPU_API_KEY="your-api-key"
```

**Linux/Mac:**
```bash
export ZHIPU_API_KEY=your-api-key
```

> 注意: 获取智谱AI API Key请访问: https://open.bigmodel.cn/

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 启动应用

**方式一: 使用启动脚本(推荐)**
```bash
启动应用.bat
```

**方式二: 直接运行**
```bash
python app.py
```

### 5. 访问应用

打开浏览器访问: http://localhost:5000

## 项目结构

```
zhouyi/
├── backend/
│   ├── bazi_calculator.py   # 八字计算核心模块
│   └── llm_analyzer.py      # LLM运势解读模块
├── templates/
│   └── index.html           # 前端页面
├── static/                  # 静态资源(可选)
├── logs/                    # 日志目录
├── prompts/                 # 提示词模板(可选)
├── app.py                   # Flask主应用
├── requirements.txt         # Python依赖
├── .env.example            # 环境变量示例
├── 启动应用.bat             # Windows启动脚本
└── README.md               # 项目说明
```

## API接口

### POST /api/calculate

计算八字并生成运势解读

**请求参数:**
```json
{
  "year": 1990,
  "month": 5,
  "day": 15,
  "hour": 14,
  "minute": 30
}
```

**返回数据:**
```json
{
  "success": true,
  "bazi_data": {
    "bazi": {
      "year": "庚午",
      "month": "己丑",
      "day": "甲寅",
      "hour": "壬申"
    },
    "rizhu": "甲",
    "wangshuai": "中和",
    "yongshen": "庚(金)",
    "jishen": "无",
    ...
  },
  "analysis": "运势解读文本...",
  "model": "glm-4.6"
}
```

### GET /api/health

健康检查接口

## 免责声明

本应用仅供学习和娱乐使用,提供的命理分析仅供参考。请勿完全依赖命理分析做重要决策。人生道路由自己主宰,建议通过努力和智慧创造美好未来。

## 注意事项

1. **API Key安全**: 请勿将API Key提交到版本控制系统
2. **环境变量**: 每次重启终端后需要重新设置环境变量
3. **依赖安装**: 确保Python版本为3.8或更高
4. **端口占用**: 如果5000端口被占用,请修改app.py中的端口号

## 开发测试

### 测试八字计算模块
```bash
python backend/bazi_calculator.py
```

### 测试LLM分析模块
```bash
python backend/llm_analyzer.py
```

## 常见问题

**Q: 提示"环境变量ZHIPU_API_KEY未设置"?**
A: 请先设置环境变量,参考"安装步骤 > 2. 设置环境变量"

**Q: 安装依赖失败?**
A: 尝试升级pip: `python -m pip install --upgrade pip`

**Q: 八字计算结果不准确?**
A: 请确保输入的公历日期时间准确,包括时辰

**Q: 运势解读生成失败?**
A: 检查API Key是否正确,网络是否正常

## 许可证

本项目仅供学习交流使用

## 联系方式

如有问题或建议,欢迎反馈
