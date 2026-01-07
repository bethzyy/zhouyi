# 更新日志 (Changelog)

## [v1.1.0] - 2025-01-07

### ✨ 新增功能

#### 1. 提示词管理系统
- ✅ 所有提示词统一存放在 `prompts/` 文件夹
- ✅ 提示词模板化,支持变量替换
- ✅ 添加 `prompts/bazi_analysis_prompt.txt` 主提示词模板
- ✅ 提供 `prompts/README.md` 使用说明

#### 2. 完善的日志系统
- ✅ AI调用全流程日志记录 (`logs/ai_calls.log`)
  - 调用元数据(时间戳、模型、参数)
  - 完整输入提示词
  - 模型响应详情(token使用、停止原因)
  - 完整输出文本
- ✅ JSON格式日志,每行一条记录
- ✅ 提供日志查看工具 `view_logs.py`
- ✅ 添加 `logs/README.md` 日志说明

#### 3. 测试文件管理
- ✅ 创建 `tests/` 文件夹统一管理测试
- ✅ 移动 `test_full.py` 到 `tests/` 目录
- ✅ 添加 `tests/README.md` 测试说明

### 🔧 改进优化

#### 代码重构
- 重构 `backend/llm_analyzer.py`:
  - 从外部文件加载提示词模板
  - 增强日志记录功能
  - 记录AI调用完整生命周期
  - 添加错误追踪

#### 日志功能
- 应用日志记录到 `logs/app.log`
- AI调用日志记录到 `logs/ai_calls.log`
- 支持日志查看和分析
- 记录Token使用情况

### 📝 文档更新

- 新增 `CHANGELOG.md` - 版本更新记录
- 更新 `prompts/README.md` - 提示词管理说明
- 更新 `logs/README.md` - 日志系统说明
- 更新 `tests/README.md` - 测试文件说明

### 🐛 问题修复

- 修复批处理文件中文乱码问题
- 新增英文版批处理文件 (`setup.bat`, `run.bat`, `check.bat`)

---

## [v1.0.0] - 2025-01-07

### 🎉 首次发布

#### 核心功能
- ✅ 八字计算核心模块
- ✅ LLM运势解读模块(使用Anthropic SDK)
- ✅ Flask后端API
- ✅ 响应式Web前端
- ✅ 完整的输入验证和错误处理

#### 技术栈
- Python 3.8+
- Flask 3.0.0
- Anthropic SDK 0.40.0
- lunar-python 1.2.0
- 智谱AI GLM-4.6

#### 文档
- README.md - 项目说明
- PROJECT_SUMMARY.md - 开发总结
- setup_guide.md - 安装指南
- 快速开始.md - 快速使用指南

---

## 使用说明

### 查看日志
```bash
# 查看最近5次AI调用
python view_logs.py

# 查看最近10次AI调用
python view_logs.py 10

# 直接查看日志文件
cat logs/ai_calls.log
cat logs/app.log
```

### 修改提示词
编辑 `prompts/bazi_analysis_prompt.txt` 文件即可

### 运行测试
```bash
python tests/test_full.py
```

### 启动应用
```bash
# 方式1: 使用批处理(推荐)
run.bat

# 方式2: 直接运行
python app.py
```

---

## 下一步计划

- [ ] 支持阴历/阳历选择
- [ ] 中国风界面设计
- [ ] 五行八卦配图
- [ ] 增加骨重计算
- [ ] Markdown格式转换显示

---

**项目地址**: `C:\D\CAIE_tool\MyAIProduct\zhouyi\`

**当前版本**: v1.1.0

**最后更新**: 2025-01-07
