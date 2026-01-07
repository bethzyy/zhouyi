"""
界面截图和分析助手
帮助用户截图并获取远程URL供AI分析
"""

import os
import webbrowser
from pathlib import Path

def create_screenshot_guide():
    """创建截图指南"""
    guide = """
╔════════════════════════════════════════════════════════════╗
║          八字算命应用 - 界面截图和分析指南              ║
╚════════════════════════════════════════════════════════════╝

📋 步骤1: 打开应用
---------------------
浏览器已自动打开,或手动访问:
http://localhost:5000

📸 步骤2: 截取截图
---------------------
方法A - Windows截图工具:
  1. 按 Win + Shift + S
  2. 选择区域或全屏
  3. 截图自动保存到: 图片/屏幕截图 文件夹

方法B - 浏览器开发者工具:
  1. 按 F12 打开开发者工具
  2. 按 Ctrl + Shift + P
  3. 输入 "screenshot"
  4. 选择 "Capture full size screenshot"
  5. 保存截图

方法C - 第三方工具:
  - ShareX (推荐)
  - Snipaste
  - 截图王

📤 步骤3: 上传截图获取远程URL
-----------------------------
推荐图床:
1. imgur.com  (免费,需翻墙)
2. imgbb.com  (免费,国内可用)
3. sm.ms     (免费,简单快捷)
4. tubeditor.com (免费,国内可用)

上传后复制图片链接(格式: https://...)

🔍 步骤4: 将URL提供给Claude
-----------------------------
告诉我图片URL,我会:
✓ 分析界面设计
✓ 识别风格特征
✓ 对比中国风要求
✓ 提供改进建议
✓ 必要时直接修改代码
✓ 迭代优化直到满意

---

🎨 中国风设计要求对照表
------------------------
□ 配色: 朱砂红、鎏金、水墨黑、宣纸白
□ 元素: 祥云、卷轴、书法字体
□ 符号: 八卦(☰☷)、五行(⚔️🌳💧🔥🏔️)
□ 布局: 留白、对称、雅致
□ 动画: 柔和、水墨晕染

---

💡 提示
-----
- 截取完整页面,包括标题和表单
- 确保截图清晰,可以看到文字和设计细节
- 如果已经测试过,可以截图结果页面

准备就绪后,提供图片URL给我! 📸
"""
    
    print(guide)
    
    # 保存指南到文件
    with open('SCREENSHOT_GUIDE.txt', 'w', encoding='utf-8') as f:
        f.write(guide)
    
    print("\n指南已保存到: SCREENSHOT_GUIDE.txt")
    print("现在打开浏览器...")

def open_browser():
    """打开浏览器"""
    url = "http://localhost:5000"
    print(f"\n正在打开浏览器: {url}")
    webbrowser.open(url)

def check_page_source():
    """检查页面源代码"""
    html_file = Path("templates/index_chinese.html")
    
    if html_file.exists():
        print(f"\n✓ 找到中国风页面: {html_file}")
        
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查关键元素
        checks = {
            '朱砂红配色': '#C23531' in content,
            '鎏金配色': '#D4AF37' in content,
            '祥云装饰': '祥云' in content or 'cloud' in content,
            '八卦符号': '☰' in content or '☷' in content,
            '五行符号': '⚔️' in content or '🌳' in content,
            '卷轴效果': 'scroll' in content,
            'Markdown渲染': 'marked.js' in content
        }
        
        print("\n界面元素检查:")
        for element, exists in checks.items():
            status = '✓' if exists else '✗'
            print(f"  {status} {element}")
        
        all_present = all(checks.values())
        
        if all_present:
            print("\n🎉 所有中国风元素都已包含!")
        else:
            print("\n⚠️  部分元素可能缺失,建议截图确认")
        
        return all_present
    else:
        print(f"\n✗ 未找到页面文件: {html_file}")
        return False

if __name__ == '__main__':
    import sys
    
    print("=" * 60)
    print(" 八字算命应用 - 界面分析助手")
    print("=" * 60)
    print()
    
    # 显示指南
    create_screenshot_guide()
    
    # 检查源代码
    print("\n正在检查页面源代码...")
    source_ok = check_page_source()
    
    # 打开浏览器
    if len(sys.argv) > 1 and sys.argv[1] == '--open':
        open_browser()
    
    print("\n" + "=" * 60)
    print("等待您的操作...")
    print("1. 查看页面(浏览器应已打开)")
    print("2. 截取截图")
    print("3. 上传到图床")
    print("4. 将URL发送给Claude进行分析")
    print("=" * 60)
