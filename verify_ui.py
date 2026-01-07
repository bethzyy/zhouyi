"""
界面验证脚本 - 检查中国风界面元素
"""

import requests
from bs4 import BeautifulSoup

def check_ui_elements():
    """检查UI中的关键元素"""
    try:
        print("=" * 60)
        print("正在检查中国风界面元素...")
        print("=" * 60)

        # 获取页面HTML
        response = requests.get('http://localhost:5000')
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')

        # 检查关键元素
        checks = []

        # 1. 检查标题
        title = soup.find('title')
        checks.append(('页面标题', title.text if title else None, '八字算命 - 国风雅韵'))

        # 2. 检查阴历阳历选择器
        calendar_select = soup.find('select', {'id': 'calendarType'})
        if calendar_select:
            options = [opt.text for opt in calendar_select.find_all('option')]
            checks.append(('阴历阳历选择器', ', '.join(options), '阳历(公历), 阴历(农历)'))
        else:
            checks.append(('阴历阳历选择器', None, '阳历(公历), 阴历(农历)'))

        # 3. 检查八卦符号
        bagua_symbols = ['☰', '☷', '☳', '☴', '☵', '☲', '☶', '☱']
        page_text = soup.get_text()
        found_bagua = [symbol for symbol in bagua_symbols if symbol in page_text]
        checks.append(('八卦符号', f"找到 {len(found_bagua)}/{len(bagua_symbols)} 个", f"找到 {len(bagua_symbols)}/{len(bagua_symbols)} 个"))

        # 4. 检查五行元素
        wuxing_keywords = ['金', '木', '水', '火', '土']
        found_wuxing = [kw for kw in wuxing_keywords if kw in page_text]
        checks.append(('五行元素', f"找到 {len(found_wuxing)}/{len(wuxing_keywords)} 个", f"找到 {len(wuxing_keywords)}/{len(wuxing_keywords)} 个"))

        # 5. 检查中国风配色
        styles = soup.find_all('style')
        has_chinese_colors = False
        for style in styles:
            if '--cinnabar-red' in style.text or '--gold-leaf' in style.text:
                has_chinese_colors = True
                break
        checks.append(('中国风配色', '✓' if has_chinese_colors else '✗', '✓'))

        # 6. 检查选项卡
        tabs = soup.find_all('button', {'class': 'tab-btn'})
        tab_names = [tab.get_text().strip() for tab in tabs]
        expected_tabs = ['八字命盘', '骨重', '运势解读']
        checks.append(('选项卡', ', '.join(tab_names), ', '.join(expected_tabs)))

        # 7. 检查Markdown渲染库
        marked_script = soup.find('script', src=lambda x: x and 'marked' in x)
        checks.append(('Markdown渲染', '✓' if marked_script else '✗', '✓'))

        # 输出检查结果
        print("\n检查结果:")
        print("-" * 60)
        all_passed = True
        for item_name, actual, expected in checks:
            status = "✓ PASS" if actual == expected else "✗ FAIL"
            if actual != expected:
                all_passed = False
            print(f"{status} | {item_name:12s} | 实际: {actual}")
            if actual != expected:
                print(f"      |             | 期望: {expected}")

        print("-" * 60)
        if all_passed:
            print("\n✓ 所有检查通过! 中国风界面已正确加载!")
        else:
            print("\n✗ 部分检查未通过, 需要进一步调整")

        print("\n关键CSS变量检查:")
        print("-" * 60)
        if has_chinese_colors:
            for style in styles:
                if '--cinnabar-red' in style.text:
                    # 提取CSS变量
                    import re
                    colors = re.findall(r'--[^:]+:\s*[^;]+;', style.text)
                    for color in colors[:5]:  # 只显示前5个
                        print(f"  {color.strip()}")
                    break

        return all_passed

    except requests.exceptions.ConnectionError:
        print("\n✗ 无法连接到 http://localhost:5000")
        print("  请确保Flask应用正在运行")
        return False
    except Exception as e:
        print(f"\n✗ 检查失败: {str(e)}")
        return False

if __name__ == '__main__':
    import sys
    try:
        success = check_ui_elements()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n检查已取消")
        sys.exit(1)
