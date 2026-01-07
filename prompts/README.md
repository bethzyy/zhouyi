# Prompts Directory

This directory contains all prompt templates used by the Bazi Fortune Telling application.

## Prompt Files

### bazi_analysis_prompt.txt
Main prompt template for bazi fortune analysis.

**Template Variables:**
- `{year_zhu}`, `{month_zhu}`, `{day_zhu}`, `{hour_zhu}` - Eight characters
- `{rizhu}` - Day master (日主)
- `{shishen_year}`, `{shishen_month}`, `{shishen_day}`, `{shishen_hour}` - Ten gods (十神)
- `{wangshuai}` - Strength (旺衰)
- `{yongshen}` - Favorable elements (喜用神)
- `{jishen}` - Unfavorable elements (忌神)
- `{wuxing_year}`, `{wuxing_month}`, `{wuxing_day}`, `{wuxing_hour}` - Five elements
- `{liunian}`, `{liuyue}`, `{liuri}` - Current fortune period

## Usage

Prompts are loaded automatically by `backend/llm_analyzer.py`:

```python
prompt = load_template('bazi_analysis_prompt.txt')
filled_prompt = prompt.format(**variables)
```

## Editing Prompts

To modify prompts:
1. Edit the `.txt` file directly
2. Use UTF-8 encoding
3. Keep template variables in `{variable_name}` format
4. Test changes after modification

## Adding New Prompts

To add a new prompt template:
1. Create a new `.txt` file in this directory
2. Use `{variable_name}` for dynamic content
3. Document the template variables in this README
4. Update the code to load the new template

## Best Practices

- Keep prompts clear and structured
- Use bullet points and sections
- Include safety guidelines (disclaimers)
- Specify output format requirements
- Test with various inputs

## Version Control

All prompts are version controlled. Track changes in git commits to maintain prompt engineering history.
