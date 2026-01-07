# 安装和使用指南

## 第一步: 准备工作

### 1. 确认Python已安装
打开命令提示符(CMD),输入:
```bash
python --version
```
应该显示: Python 3.8 或更高版本

如果没有安装Python,请访问: https://www.python.org/downloads/

### 2. 获取智谱AI API Key
访问: https://open.bigmodel.cn/
- 注册账号
- 获取API Key (格式类似: 12345678.abcdefg)

---

## 第二步: 安装依赖

### 方式A: 手动安装(推荐)
```bash
# 进入项目目录
cd C:\D\CAIE_tool\MyAIProduct\zhouyi

# 安装依赖
pip install Flask==3.0.0
pip install flask-cors==4.0.0
pip install anthropic==0.40.0
pip install lunar-python==1.2.0
```

### 方式B: 使用requirements.txt
```bash
cd C:\D\CAIE_tool\MyAIProduct\zhouyi
pip install -r requirements.txt
```

---

## 第三步: 设置环境变量

每次打开新的命令提示符窗口都需要设置:

```bash
set ZHIPU_API_KEY=你的API_Key
```

例如:
```bash
set ZHIPU_API_KEY=12345678.abcdefg
```

**验证是否设置成功:**
```bash
echo %ZHIPU_API_KEY%
```
应该显示你的API Key

---

## 第四步: 启动应用

### 方式1: 使用简化启动脚本(推荐)
```bash
cd C:\D\CAIE_tool\MyAIProduct\zhouyi
start.bat
```

### 方式2: 使用原始启动脚本
```bash
cd C:\D\CAIE_tool\MyAIProduct\zhouyi
启动应用.bat
```

### 方式3: 直接运行
```bash
cd C:\D\CAIE_tool\MyAIProduct\zhouyi
python app.py
```

---

## 第五步: 访问应用

打开浏览器,访问:
```
http://localhost:5000
```

应该能看到八字算命的主页面。

---

## 常见问题解决

### Q1: 提示"Python不是内部或外部命令"
**原因**: Python未安装或未加入PATH

**解决方法**:
1. 重新安装Python,勾选"Add Python to PATH"
2. 或手动添加Python到系统环境变量

### Q2: pip install失败
**原因**: 网络问题或pip版本过旧

**解决方法**:
```bash
# 升级pip
python -m pip install --upgrade pip

# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q3: 提示"ModuleNotFoundError: No module named 'lunar'"
**原因**: lunar-python包名不对

**解决方法**:
```bash
pip uninstall lunar
pip install lunar-python==1.2.0
```

### Q4: 提示"环境变量ZHIPU_API_KEY未设置"
**原因**: 未设置环境变量

**解决方法**:
```bash
set ZHIPU_API_KEY=你的API_Key
```

然后重新启动应用。

### Q5: 启动脚本中文乱码
**原因**: Windows控制台编码问题

**解决方法**:
使用 `start.bat` (英文版启动脚本) 而不是 `启动应用.bat`

### Q6: 端口5000被占用
**原因**: 其他程序使用了5000端口

**解决方法**:

修改 `app.py` 最后一行:
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

然后访问 http://localhost:5001

### Q7: 浏览器无法访问
**原因**: 防火墙或应用未启动

**解决方法**:
1. 检查命令提示符窗口是否显示"Running on http://0.0.0.0:5000"
2. 临时关闭防火墙测试
3. 尝试用 127.0.0.1 代替 localhost

---

## 测试功能

运行测试脚本验证安装:
```bash
cd C:\D\CAIE_tool\MyAIProduct\zhouyi
python test_full.py
```

应该看到:
```
✓ 环境变量 ZHIPU_API_KEY 已设置
✓ 八字计算成功
✓ LLM分析成功
```

---

## 永久设置环境变量(可选)

如果不想每次都设置环境变量,可以永久设置:

### Windows 10/11:
1. 右键"此电脑" -> "属性"
2. "高级系统设置" -> "环境变量"
3. 在"用户变量"中新建:
   - 变量名: `ZHIPU_API_KEY`
   - 变量值: 你的API Key
4. 点击"确定"保存
5. 重启命令提示符

### 命令行方式(需要管理员权限):
```bash
setx ZHIPU_API_KEY "你的API_Key"
```

---

## 卸载和清理

如果需要完全卸载:
```bash
# 卸载Python包
pip uninstall Flask flask-cors anthropic lunar-python

# 删除虚拟环境(如果有)
deactivate

# 删除项目文件夹
rd /s /q C:\D\CAIE_tool\MyAIProduct\zhouyi
```

---

## 技术支持

如遇到其他问题:
1. 检查Python版本: `python --version`
2. 检查pip版本: `pip --version`
3. 查看错误日志: `logs/app.log`
4. 运行测试脚本: `python test_full.py`

---

**祝你使用愉快!** ✨
