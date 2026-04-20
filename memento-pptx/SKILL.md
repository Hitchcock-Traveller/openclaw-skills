---
name: memento-pptx
description: |
  PowerPoint演示文稿技能。当用户想要处理.pptx文件时使用，包括：创建幻灯片/演示文稿，读取/解析/提取pptx内容，编辑/修改/更新现有演示文稿，合并/拆分幻灯片文件，处理模板/布局/演讲者备注/批注等。触发词：pptx、PowerPoint、幻灯片、presentation、deck、slides等。
allowed-tools: [Command(bash)]
tags: [pptx, powerpoint, presentation, slides, deck]
---

# PPTX Skill

## Quick Reference

| Task | Guide |
|------|-------|
| Read/analyze content | `python -m markitdown presentation.pptx` |
| Edit or create from template | Read editing.md |
| Create from scratch (default) | Use python-pptx |
| Create from scratch (advanced) | Read pptxgenjs.md (requires Node.js) |

## Reading Content

```bash
# Text extraction
python -m markitdown presentation.pptx

# Visual overview
python scripts/thumbnail.py presentation.pptx

# Raw XML
python scripts/office/unpack.py presentation.pptx unpacked/
```

## Creating from Scratch

Use `python-pptx` to create presentations.

### Basic Presentation

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs = Presentation()
prs.slide_width = Inches(13.333)   # Widescreen 16:9
prs.slide_height = Inches(7.5)

# Title slide
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
slide.shapes.title.text = "Presentation Title"
slide.placeholders[1].text = "Subtitle text"

prs.save('output.pptx')
```

### Adding Text Boxes

```python
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

slide_layout = prs.slide_layouts[6]  # Blank layout
slide = prs.slides.add_slide(slide_layout)

txBox = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(8), Inches(2))
tf = txBox.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.text = "Title Text"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = RGBColor(0x1E, 0x27, 0x61)
```

### Adding Tables

```python
rows, cols = 4, 3
table = slide.shapes.add_table(rows, cols,
    Inches(1), Inches(1.5), Inches(8), Inches(3)).table

# Set column widths
table.columns[0].width = Inches(3)

# Header row
headers = ['Name', 'Role', 'Status']
for i, header in enumerate(headers):
    cell = table.cell(0, i)
    cell.text = header
    for paragraph in cell.text_frame.paragraphs:
        paragraph.font.bold = True

# Data rows
data = [['Project A', 'Active', 'On track'], ['Project B', 'Planning', 'Pending']]
for i, row_data in enumerate(data):
    for j, text in enumerate(row_data):
        table.cell(i+1, j).text = text
```

### Adding Images

```python
slide.shapes.add_picture('image.png',
    left=Inches(1), top=Inches(1),
    width=Inches(5))
```

## Design Ideas

### Color Palettes

| Theme | Primary | Secondary | Accent |
|-------|---------|-----------|--------|
| **Midnight Executive** | `1E2761` (navy) | `CADCFC` (ice blue) | `FFFFFF` |
| **Forest & Moss** | `2C5F2D` (forest) | `97BC62` (moss) | `F5F5F5` |
| **Ocean Gradient** | `065A82` (deep blue) | `1C7293` (teal) | `21295C` |

### Typography

| Element | Size |
|---------|------|
| Slide title | 36-44pt bold |
| Section header | 20-24pt bold |
| Body text | 14-16pt |
| Captions | 10-12pt |

### Tips

- **Every slide needs a visual element** — image, chart, icon, or shape
- **Dominance over equality**: One color should dominate (60-70% visual weight)
- **Dark/light contrast**: Dark backgrounds for title + conclusion, light for content

## QA (Required)

```bash
# Check content
python -m markitdown output.pptx

# Check for leftover placeholder text
python -m markitdown output.pptx | grep -iE "xxxx|lorem|ipsum"

# Convert to images for visual inspection
python scripts/office/soffice.py --headless --convert-to pdf output.pptx
pdftoppm -jpeg -r 150 output.pdf slide
```

## Dependencies

- python-pptx
- Pillow
- markitdown[pptx]
