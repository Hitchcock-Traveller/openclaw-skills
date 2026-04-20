---
name: memento-xlsx
description: |
  Excel电子表格处理技能。当用户想要处理电子表格文件时使用，包括：读取/编辑/修复xlsx/xlsm/csv/tsv文件，添加列/计算公式/格式化/图表/数据清洗，创建新电子表格，转换表格格式等。触发词：xlsx、Excel、spreadsheet、.xls文件、电子表格等。
allowed-tools: [Command(bash)]
tags: [xlsx, excel, spreadsheet, csv, data-processing, formulas]
---

# XLSX Skill

## Overview

A user may ask you to create, edit, or analyze the contents of an .xlsx file.

## Important Requirements

**LibreOffice Required for Formula Recalculation**: Use `scripts/recalc.py` script to recalculate formula values.

## Reading and analyzing data

### Data analysis with pandas
```python
import pandas as pd

# Read Excel
df = pd.read_excel('file.xlsx')  # Default: first sheet
all_sheets = pd.read_excel('file.xlsx', sheet_name=None)  # All sheets as dict

# Analyze
df.head()      # Preview data
df.info()      # Column info
df.describe()  # Statistics

# Write Excel
df.to_excel('output.xlsx', index=False)
```

## CRITICAL: Use Formulas, Not Hardcoded Values

**Always use Excel formulas instead of calculating values in Python and hardcoding them.**

### ❌ WRONG - Hardcoding
```python
total = df['Sales'].sum()
sheet['B10'] = total  # Hardcodes 5000
```

### ✅ CORRECT - Using Excel Formulas
```python
sheet['B10'] = '=SUM(B2:B9)'
sheet['C5'] = '=(C4-C2)/C2'
```

## Common Workflow

1. **Choose tool**: pandas for data, openpyxl for formulas/formatting
2. **Create/Load**: Create new workbook or load existing file
3. **Modify**: Add/edit data, formulas, and formatting
4. **Save**: Write to file
5. **Recalculate formulas (MANDATORY)**: 
   ```bash
   python scripts/recalc.py output.xlsx
   ```
6. **Verify and fix any errors**

## Creating new Excel files

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

wb = Workbook()
sheet = wb.active

sheet['A1'] = 'Hello'
sheet['B1'] = 'World'
sheet['B2'] = '=SUM(A1:A10)'

# Formatting
sheet['A1'].font = Font(bold=True, color='FF0000')
sheet['A1'].fill = PatternFill('solid', start_color='FFFF00')
sheet['A1'].alignment = Alignment(horizontal='center')

wb.save('output.xlsx')
```

## Editing existing Excel files

```python
from openpyxl import load_workbook

wb = load_workbook('existing.xlsx')
sheet = wb.active

sheet['A1'] = 'New Value'
sheet.insert_rows(2)
sheet.delete_cols(3)

wb.save('modified.xlsx')
```

## Recalculating formulas

Excel files created by openpyxl contain formulas but not calculated values. Use:

```bash
python scripts/recalc.py <excel_file> [timeout_seconds]
```

Returns JSON with error details:
```json
{
  "status": "success",
  "total_errors": 0,
  "error_summary": {}
}
```

## Best Practices

### Library Selection
- **pandas**: Best for data analysis, bulk operations
- **openpyxl**: Best for complex formatting, formulas, Excel-specific features

### Color Coding Standards (Financial models)
- **Blue text**: Hardcoded inputs
- **Black text**: ALL formulas and calculations
- **Green text**: Links from other worksheets
- **Red text**: External links to other files
- **Yellow background**: Key assumptions needing attention

## Dependencies

- openpyxl
- pandas
