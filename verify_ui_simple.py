"""
界面验证脚本 - 检查中国风界面元素 (简化版)
"""

import requests
from bs4 import BeautifulSoup
import sys

def check_ui_elements():
    """检查UI中的关键元素"""
    try:
        # 获取页面HTML
        response = requests.get('http://localhost:5000')
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')

        # 检查关键元素
        results = []

        # 1. 检查标题
        title = soup.find('title')
        results.append(f"Title: {title.text if title else 'NOT FOUND'}")

        # 2. 检查阴历阳历选择器
        calendar_select = soup.find('select', {'id': 'calendarType'})
        if calendar_select:
            options = [opt.text for opt in calendar_select.find_all('option')]
            results.append(f"Calendar Selector: {', '.join(options)}")
        else:
            results.append("Calendar Selector: NOT FOUND")

        # 3. 检查八卦符号
        bagua_symbols = ['☰', '☷', '☳', '☴', '☵', '☲', '☶', '☱']
        page_text = soup.get_text()
        found_bagua = [symbol for symbol in bagua_symbols if symbol in page_text]
        results.append(f"Bagua Symbols: {len(found_bagua)}/{len(bagua_symbols)} found")

        # 4. 检查五行元素
        wuxing_keywords = ['金', '木', '水', '火', '土']
        found_wuxing = [kw for kw in wuxing_keywords if kw in page_text]
        results.append(f"Wuxing Elements: {len(found_wuxing)}/{len(wuxing_keywords)} found")

        # 5. 检查中国风配色
        styles = soup.find_all('style')
        has_chinese_colors = False
        for style in styles:
            if '--cinnabar-red' in style.text or '--gold-leaf' in style.text:
                has_chinese_colors = True
                break
        results.append(f"Chinese Style Colors: {'YES' if has_chinese_colors else 'NO'}")

        # 6. 检查选项卡
        tabs = soup.find_all('button', {'class': 'tab-btn'})
        tab_names = [tab.get_text().strip() for tab in tabs]
        results.append(f"Tabs: {', '.join(tab_names)}")

        # 7. 检查Markdown渲染库
        marked_script = soup.find('script', src=lambda x: x and 'marked' in x)
        results.append(f"Markdown Library: {'YES' if marked_script else 'NO'}")

        # 输出结果
        with open('ui_verification.txt', 'w', encoding='utf-8') as f:
            f.write("UI VERIFICATION RESULTS\n")
            f.write("="*60 + "\n\n")
            for result in results:
                f.write(result + "\n")

        # 同时输出到控制台(避免特殊字符)
        print("UI Verification completed!")
        print("Results saved to: ui_verification.txt")
        print("\n" + "\n".join(results))

        return True

    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to http://localhost:5000")
        print("Please ensure Flask app is running")
        return False
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    check_ui_elements()
