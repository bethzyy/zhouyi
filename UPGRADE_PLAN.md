# 八字算命应用 - 功能升级方案

## 已完成 ✅

### 1. 阴历/阳历选择和自动转换 ✅
- **后端**: `backend/bazi_calculator.py`
  - 添加 `is_lunar` 参数支持
  - 自动转换农历/公历
  - 返回转换后的日期信息

### 2. 骨重计算功能 ✅  
- **新增**: `backend/guzhong_calculator.py`
  - 男命骨重表(60甲子)
  - 女命骨重表(60甲子)
  - 四柱骨重汇总
  - 骨重歌诀解读

---

## 待实现功能

### 3. 中国风界面设计 🎨

#### 配色方案
```css
/* 主色 */
--cinnabar-red: #C23531;      /* 朱砂红 */
--ink-black: #2C3E50;         /* 墨黑 */
--gold-leaf: #D4AF37;         /* 鎏金 */
--rice-paper: #F5F5DC;        /* 宣纸白 */
--ink-gray: #708090;          /* 水墨灰 */
```

#### 设计元素
- 🏮 祥云纹边框装饰
- 📜 卷轴样式布局
- ☯️ 八卦符号(乾坤离坎...)
- ⚪️ 五行符号(金木水火土)
- 🖌️ 水墨画背景
- ✍️ 书法字体标题

#### 布局结构
```
┌──────────────────────────────────┐
│  🏮 八字命理 - 周易算命 🏮        │
├──────────────────────────────────┤
│  【生辰输入】                    │
│  ○ 阳历  ○ 阴历  (新增)          │
│  年月日时选择器                  │
│  性别: ○ 男 ○ 女 (骨重计算用)    │
│  🖐️ 点击测算                     │
├──────────────────────────────────┤
│  【八字命盘】                    │
│  ☰ 年柱  ☷ 月柱                 │
│  ☳ 日柱  ☶ 时柱                 │
│  (配八卦符号)                    │
│                                   │
│  【五行强弱】                    │
│  金⚪️ 木⚪️ 水⚪️ 火⚪️ 土⚪️       │
│  [======     ]                  │
│  (动态显示强弱比例)              │
│                                   │
│  【骨重】(新增)                  │
│  年柱: 1两2钱                     │
│  月柱: 9钱                        │
│  日柱: 1两2钱                     │
│  时柱: 1两5钱                     │
│  总骨重: 4两8钱                   │
│  歌诀: 名利双收显赫人...          │
├──────────────────────────────────┤
│  【运势解读】                    │
│  (Markdown格式渲染) (新增)       │
│  卷轴展开样式                    │
└──────────────────────────────────┘
```

---

### 4. 五行八卦配图 🔮

#### 八卦符号映射
```javascript
const BAGUA_MAP = {
    '乾': '☰', '坤': '☷', '震': '☳', '巽': '☴',
    '坎': '☵', '离': '☲', '艮': '☶', '兑': '☱'
}

// 根据地支映射八卦
const DIZHI_TO_BAGUA = {
    '子': '坎', '丑': '艮', '寅': '震', '卯': '震',
    '辰': '巽', '巳': '离', '午': '离', '未': '坤',
    '申': '兑', '酉': '兑', '戌': '乾', '亥': '乾'
}
```

#### 五行符号和颜色
```javascript
const WUXING = {
    '金': { symbol: '⚔️', color: '#D4AF37' },
    '木': { symbol: '🌳', color: '#228B22' },
    '水': { symbol: '💧', color: '#1E90FF' },
    '火': { symbol: '🔥', color: '#FF4500' },
    '土': { symbol: '🏔️', color: '#8B4513' }
}
```

---

### 5. Markdown渲染 📝

#### 方案A: 使用marked.js
```html
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script>
function renderMarkdown(markdownText) {
    return marked.parse(markdownText);
}
</script>
```

#### 方案B: 简单正则替换
```javascript
function simpleMarkdown(text) {
    return text
        .replace(/^### (.*$)/gim, '<h3>$1</h3>')
        .replace(/^## (.*$)/gim, '<h2>$1</h2>')
        .replace(/^# (.*$)/gim, '<h1>$1</h1>')
        .replace(/\*\*(.*)\*\*/gim, '<b>$1</b>')
        .replace(/\*(.*)\*/gim, '<i>$1</i>')
        .replace(/\n/gim, '<br>');
}
```

---

## 实现步骤

### 第1步: 创建中国风HTML
- 文件: `templates/chinese_style.html`
- 应用所有中国风元素

### 第2步: 集成骨重API
- 修改 `app.py`,添加骨重计算接口
- 前端调用并显示

### 第3步: 添加Markdown渲染
- 引入marked.js
- 渲染AI返回的运势分析

### 第4步: 五行八卦可视化
- 添加八卦符号显示
- 五行强弱图表

---

## API接口更新

### 新增: 骨重计算接口
```python
@app.route('/api/guzhong', methods=['POST'])
def calculate_guzhong():
    data = request.get_json()
    result = GuzhongCalculator.calculate(
        data['year_zhu'],
        data['month_zhu'],
        data['day_zhu'],
        data['hour_zhu'],
        data.get('gender', 'male')
    )
    return jsonify(result)
```

### 更新: 八字计算接口
```python
# 已添加 is_lunar 参数
bazi_result = calculator.calculate(
    year, month, day, hour, minute, 
    is_lunar=is_lunar  # 新增
)
```

---

## 前端更新要点

### 1. 阴历/阳历选择
```html
<select id="calendarType">
    <option value="solar">阳历(公历)</option>
    <option value="lunar">阴历(农历)</option>
</select>
```

### 2. 性别选择(骨重计算)
```html
<select id="gender">
    <option value="male">男</option>
    <option value="female">女</option>
</select>
```

### 3. Markdown渲染区域
```html
<div id="analysisContent" class="markdown-body">
    <!-- Markdown内容渲染到这里 -->
</div>
```

---

## 时间估算

- 骨重功能: ✅ 已完成
- 阴历/阳历: ✅ 已完成
- 中国风界面: ⏱️ 约30-45分钟
- Markdown渲染: ⏱️ 约15分钟
- 五行八卦配图: ⏱️ 约20分钟

**总计**: 约1-2小时

---

## 下一步行动

可以选择:

**A. 我立即创建完整的中国风界面**
- 包含所有5个功能
- 预计耗时1-2小时

**B. 分步实现**
1. 先实现骨重显示(15分钟)
2. 再添加Markdown渲染(15分钟)
3. 最后完整中国风改造(1小时)

**C. 提供代码框架**
- 我提供关键代码和设计
- 你可以自行调整和完善

---

**请告诉我选择哪个方案?** 🎯
