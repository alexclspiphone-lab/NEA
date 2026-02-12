#!/usr/bin/env python3
"""Generate a formatted Word document from all NEA section markdown files.
Handles Analysis (1.x) and Design (2.x) sections with proper formatting
for code blocks, ASCII diagrams, tables, bullet points, and inline code."""

import re
import os
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

BASE_DIR = os.path.join(os.path.dirname(__file__), '..')
ANALYSIS_DIR = os.path.join(BASE_DIR, 'outputs', 'analysis')
DESIGN_DIR = os.path.join(BASE_DIR, 'outputs', 'design')
DOCX_PATH = os.path.join(BASE_DIR, 'outputs', 'Analysis - NEA Coursework.docx')

ANALYSIS_FILES = [
    '1-1-problem-identification.md',
    '1-2-stakeholder-research.md',
    '1-3-existing-solutions.md',
    '1-4-proposed-features.md',
    '1-5-hw-sw-requirements.md',
    '1-6-success-criteria.md',
    '1-7-limitations.md',
]

DESIGN_FILES = [
    '2-1-system-overview.md',
    '2-2-database-design.md',
    '2-3-key-algorithms.md',
    '2-4-ui-design.md',
    '2-5-data-structures.md',
    '2-6-test-strategy.md',
]

# Colour palette
DARK_NAVY = RGBColor(0x1A, 0x1A, 0x2E)
MID_BLUE = RGBColor(0x2B, 0x47, 0x7A)
BODY_TEXT = RGBColor(0x2D, 0x2D, 0x2D)
LIGHT_GREY = RGBColor(0x6B, 0x6B, 0x6B)
TABLE_BG = "2B477A"
TABLE_ALT = "F2F6FC"
CODE_BG = "F5F5F5"
CODE_BORDER = "E0E0E0"
GREEN = RGBColor(0x27, 0x7A, 0x3E)
RED = RGBColor(0xC0, 0x39, 0x2B)
AMBER = RGBColor(0xD4, 0x8A, 0x0B)
CODE_TEXT = RGBColor(0x33, 0x33, 0x33)


def setup_styles(doc):
    """Configure document styles."""
    for section in doc.sections:
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.54)
        section.right_margin = Cm(2.54)

    # Normal
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)
    style.font.color.rgb = BODY_TEXT
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.line_spacing = 1.15

    # Heading 1
    h1 = doc.styles['Heading 1']
    h1.font.name = 'Calibri'
    h1.font.size = Pt(24)
    h1.font.bold = True
    h1.font.color.rgb = DARK_NAVY
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(16)
    h1.paragraph_format.line_spacing = 1.1

    # Heading 2
    h2 = doc.styles['Heading 2']
    h2.font.name = 'Calibri'
    h2.font.size = Pt(14)
    h2.font.bold = True
    h2.font.color.rgb = MID_BLUE
    h2.paragraph_format.space_before = Pt(20)
    h2.paragraph_format.space_after = Pt(8)
    h2.paragraph_format.line_spacing = 1.1

    # Heading 3
    h3 = doc.styles['Heading 3']
    h3.font.name = 'Calibri'
    h3.font.size = Pt(11.5)
    h3.font.bold = True
    h3.font.color.rgb = MID_BLUE
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(4)


def add_page_numbers(doc):
    """Add page numbers to footer."""
    for section in doc.sections:
        footer = section.footer
        footer.is_linked_to_previous = False
        p = footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
        run._r.append(fldChar1)
        run2 = p.add_run()
        instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
        run2._r.append(instrText)
        run3 = p.add_run()
        fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
        run3._r.append(fldChar2)
        for r in [run, run2, run3]:
            r.font.size = Pt(9)
            r.font.color.rgb = LIGHT_GREY
            r.font.name = 'Calibri'


def add_title_page(doc):
    """Add a clean title page."""
    for _ in range(5):
        doc.add_paragraph('')

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run('NEA Coursework')
    run.font.size = Pt(34)
    run.font.bold = True
    run.font.color.rgb = DARK_NAVY
    run.font.name = 'Calibri'

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run('OCR A-Level Computer Science NEA (H446/03)')
    run.font.size = Pt(14)
    run.font.color.rgb = LIGHT_GREY
    run.font.name = 'Calibri'
    subtitle.paragraph_format.space_before = Pt(6)

    doc.add_paragraph('')
    divider = doc.add_paragraph()
    divider.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = divider.add_run('\u2500' * 30)
    run.font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
    run.font.size = Pt(11)

    doc.add_paragraph('')

    desc = doc.add_paragraph()
    desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = desc.add_run('A Video Learning Tool for Active Engagement\nDuring Student Revision')
    run.font.size = Pt(13)
    run.font.italic = True
    run.font.color.rgb = LIGHT_GREY
    run.font.name = 'Calibri'

    doc.add_paragraph('')
    doc.add_paragraph('')

    # Table of contents overview
    overview = doc.add_paragraph()
    overview.alignment = WD_ALIGN_PARAGRAPH.CENTER
    overview.paragraph_format.space_before = Pt(24)
    sections = [
        '1. Analysis of the Problem',
        '    1.1  Problem Identification',
        '    1.2  Stakeholder Research',
        '    1.3  Investigation of Existing Solutions',
        '    1.4  Proposed Features',
        '    1.5  Hardware and Software Requirements',
        '    1.6  Success Criteria',
        '    1.7  Limitations of the Proposed Solution',
        '',
        '2. Design',
        '    2.1  System Overview and Decomposition',
        '    2.2  Database Design',
        '    2.3  Key Algorithms',
        '    2.4  User Interface Design',
        '    2.5  Data Structures and Key Variables',
        '    2.6  Test Strategy',
    ]
    for i, s in enumerate(sections):
        if s == '':
            run = overview.add_run('\n')
            continue
        run = overview.add_run(s)
        if s.startswith('1.') or s.startswith('2.'):
            run.font.size = Pt(11)
            run.font.bold = True
            run.font.color.rgb = DARK_NAVY
        else:
            run.font.size = Pt(10.5)
            run.font.color.rgb = LIGHT_GREY
        run.font.name = 'Calibri'
        if i < len(sections) - 1:
            run = overview.add_run('\n')

    doc.add_page_break()


def add_horizontal_rule(doc):
    """Add a subtle horizontal rule between sections."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run('\u2500' * 40)
    run.font.color.rgb = RGBColor(0xDD, 0xDD, 0xDD)
    run.font.size = Pt(8)


def parse_inline_formatting(paragraph, text):
    """Parse markdown inline formatting (bold, italic, inline code) and add runs."""
    # Split on bold, italic, and inline code patterns
    parts = re.split(r'(`[^`]+`|\*\*.*?\*\*|\*[^*]+?\*)', text)
    for part in parts:
        if not part:
            continue
        if part.startswith('`') and part.endswith('`'):
            run = paragraph.add_run(part[1:-1])
            run.font.name = 'Consolas'
            run.font.size = Pt(9.5)
            run.font.color.rgb = CODE_TEXT
            # Add light background shading to inline code
            shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F0F0F0" w:val="clear"/>')
            run._r.get_or_add_rPr().append(shading)
        elif part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith('*') and part.endswith('*') and not part.startswith('**'):
            run = paragraph.add_run(part[1:-1])
            run.italic = True
        else:
            paragraph.add_run(part)
    return paragraph


def parse_table(lines):
    """Parse markdown table lines into rows of cells."""
    rows = []
    for line in lines:
        line = line.strip()
        if line.startswith('|') and line.endswith('|'):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            if all(re.match(r'^[-:\s]+$', c) for c in cells):
                continue
            rows.append(cells)
    return rows


def add_table_to_doc(doc, rows, is_wide=False):
    """Add a formatted table with auto-width adjustment."""
    if not rows:
        return

    num_cols = len(rows[0])
    num_rows = len(rows)
    table = doc.add_table(rows=num_rows, cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'

    # Calculate column widths based on content
    available_width = Cm(15.92)  # A4 - margins

    if num_cols <= 3:
        col_widths = [available_width / num_cols] * num_cols
    elif num_cols <= 5:
        # First column slightly wider
        first_w = available_width * 0.25
        rest_w = (available_width - first_w) / (num_cols - 1)
        col_widths = [first_w] + [rest_w] * (num_cols - 1)
    else:
        # Wide tables (like test plan) - distribute proportionally
        col_widths = [available_width / num_cols] * num_cols

    for i, row_data in enumerate(rows):
        row = table.rows[i]
        for j, cell_text in enumerate(row_data):
            cell = row.cells[j]
            try:
                cell.width = int(col_widths[j])
            except (IndexError, ValueError):
                pass
            cell.text = ''
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)

            if i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER

            display_text = cell_text.replace(':--:', '').replace(':-:', '')

            # Check for Yes/No/Partial for colour coding
            base_text = display_text.split('(')[0].strip() if '(' in display_text else display_text

            # Use inline formatting parser for cell content
            if i > 0 and ('`' in display_text or '**' in display_text or '*' in display_text):
                parse_inline_formatting(p, display_text)
                for run in p.runs:
                    if run.font.size is None:
                        run.font.size = Pt(9)
                    if run.font.name is None or run.font.name == 'Calibri':
                        if '`' not in cell_text:  # Don't override monospace
                            run.font.name = 'Calibri'
            else:
                run = p.add_run(display_text)
                run.font.size = Pt(9)
                run.font.name = 'Calibri'

                if i == 0:
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                else:
                    if j > 0:
                        if base_text == 'Yes':
                            run.font.color.rgb = GREEN
                            run.bold = True
                        elif base_text == 'No':
                            run.font.color.rgb = RED
                        elif base_text in ('Partial', 'Weak'):
                            run.font.color.rgb = AMBER
                    elif j == 0:
                        run.bold = True

            # Header row styling
            if i == 0:
                shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{TABLE_BG}"/>')
                cell._tc.get_or_add_tcPr().append(shading)
            elif i % 2 == 0:
                shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{TABLE_ALT}"/>')
                cell._tc.get_or_add_tcPr().append(shading)

            # Cell padding
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_mar = parse_xml(
                f'<w:tcMar {nsdecls("w")}>'
                '  <w:top w:w="45" w:type="dxa"/>'
                '  <w:bottom w:w="45" w:type="dxa"/>'
                '  <w:left w:w="70" w:type="dxa"/>'
                '  <w:right w:w="70" w:type="dxa"/>'
                '</w:tcMar>'
            )
            tc_pr.append(tc_mar)

    spacer = doc.add_paragraph('')
    spacer.paragraph_format.space_before = Pt(4)
    spacer.paragraph_format.space_after = Pt(4)


def add_code_block(doc, code_lines):
    """Add a formatted code block with monospace font and grey background."""
    for line_idx, code_line in enumerate(code_lines):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.left_indent = Cm(0.5)

        if code_line.strip() == '':
            run = p.add_run(' ')
        else:
            run = p.add_run(code_line)

        run.font.name = 'Consolas'
        run.font.size = Pt(8.5)
        run.font.color.rgb = CODE_TEXT

        # Add background shading to each paragraph
        pPr = p._p.get_or_add_pPr()
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{CODE_BG}" w:val="clear"/>')
        pPr.append(shading)

    # Small spacer after code block
    spacer = doc.add_paragraph('')
    spacer.paragraph_format.space_before = Pt(4)
    spacer.paragraph_format.space_after = Pt(4)


def add_figure_placeholder(doc, text):
    """Add an italic, centered figure placeholder."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(8)
    # Strip the *[ ]* wrapper
    clean = text.strip()
    if clean.startswith('*[') and clean.endswith(']*'):
        clean = clean[2:-2]
    elif clean.startswith('*') and clean.endswith('*'):
        clean = clean[1:-1]
    run = p.add_run(clean)
    run.italic = True
    run.font.size = Pt(10)
    run.font.color.rgb = LIGHT_GREY
    run.font.name = 'Calibri'


def add_bullet_point(doc, text, level=0):
    """Add a bullet point with proper formatting."""
    p = doc.add_paragraph()
    indent = Cm(0.6 + level * 0.6)
    p.paragraph_format.left_indent = indent
    p.paragraph_format.hanging_indent = Cm(0.4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.space_before = Pt(2)

    bullet_run = p.add_run('\u2022 ')
    bullet_run.font.color.rgb = MID_BLUE
    bullet_run.font.size = Pt(11)

    parse_inline_formatting(p, text)
    return p


def process_markdown_file(doc, filepath):
    """Process a single markdown file and add its content to the document."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    i = 0
    table_lines = []
    in_table = False
    in_code_block = False
    code_lines = []
    code_lang = ''

    while i < len(lines):
        line = lines[i]

        # Code block start/end
        if line.strip().startswith('```'):
            if in_code_block:
                # End of code block
                add_code_block(doc, code_lines)
                code_lines = []
                in_code_block = False
                i += 1
                continue
            else:
                # Start of code block - flush any pending table
                if in_table:
                    rows = parse_table(table_lines)
                    add_table_to_doc(doc, rows)
                    table_lines = []
                    in_table = False
                in_code_block = True
                code_lang = line.strip()[3:].strip()
                i += 1
                continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # Table detection
        if line.strip().startswith('|') and '|' in line.strip()[1:]:
            in_table = True
            table_lines.append(line)
            i += 1
            continue
        elif in_table:
            rows = parse_table(table_lines)
            add_table_to_doc(doc, rows)
            table_lines = []
            in_table = False

        # Skip empty lines
        if not line.strip():
            i += 1
            continue

        # Figure placeholders *[Figure ...]*
        if re.match(r'^\s*\*\[Figure\s+', line.strip()):
            add_figure_placeholder(doc, line)
            i += 1
            continue

        # Heading 2 (## Section Title)
        if line.startswith('## '):
            heading_text = line[3:].strip()
            doc.add_heading(heading_text, level=2)
            i += 1
            continue

        # Heading 3 (### Subsection Title)
        if line.startswith('### '):
            heading_text = line[4:].strip()
            doc.add_heading(heading_text, level=3)
            i += 1
            continue

        # Bold standalone labels -> Heading 3 (only if no other text follows)
        bold_match = re.match(r'^\*\*(.+?)\*\*\s*$', line.strip())
        if bold_match and not line.strip().startswith('- **'):
            doc.add_heading(bold_match.group(1), level=3)
            i += 1
            continue

        # Bullet points (- text or - **bold**: text)
        bullet_match = re.match(r'^(\s*)- (.+)$', line)
        if bullet_match:
            indent_level = len(bullet_match.group(1)) // 2
            bullet_text = bullet_match.group(2)
            add_bullet_point(doc, bullet_text, level=indent_level)
            i += 1
            continue

        # Numbered list items
        num_match = re.match(r'^(\d+)\.\s+(.+)$', line.strip())
        if num_match:
            num = num_match.group(1)
            text = num_match.group(2)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.hanging_indent = Cm(0.6)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.space_before = Pt(3)

            num_run = p.add_run(f'{num}. ')
            num_run.bold = True
            num_run.font.color.rgb = MID_BLUE
            num_run.font.size = Pt(11)

            parse_inline_formatting(p, text)
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.space_before = Pt(2)
        parse_inline_formatting(p, line.strip())
        i += 1

    # Handle remaining table or code block
    if in_table and table_lines:
        rows = parse_table(table_lines)
        add_table_to_doc(doc, rows)
    if in_code_block and code_lines:
        add_code_block(doc, code_lines)


def main():
    doc = Document()
    setup_styles(doc)
    add_title_page(doc)
    add_page_numbers(doc)

    # ========== ANALYSIS SECTION ==========
    doc.add_heading('1. Analysis of the Problem', level=1)

    for idx, filename in enumerate(ANALYSIS_FILES):
        filepath = os.path.join(ANALYSIS_DIR, filename)
        if not os.path.exists(filepath):
            print(f"WARNING: {filepath} not found, skipping.")
            continue
        process_markdown_file(doc, filepath)
        if idx < len(ANALYSIS_FILES) - 1:
            add_horizontal_rule(doc)

    # Page break between major sections
    doc.add_page_break()

    # ========== DESIGN SECTION ==========
    doc.add_heading('2. Design', level=1)

    for idx, filename in enumerate(DESIGN_FILES):
        filepath = os.path.join(DESIGN_DIR, filename)
        if not os.path.exists(filepath):
            print(f"WARNING: {filepath} not found, skipping.")
            continue
        process_markdown_file(doc, filepath)
        if idx < len(DESIGN_FILES) - 1:
            add_horizontal_rule(doc)

    # Save
    abs_path = os.path.abspath(DOCX_PATH)
    doc.save(abs_path)
    print(f"\nDocument saved to: {abs_path}")

    # Word count summary
    print("\n--- Word Counts ---")
    total_words = 0

    print("\nAnalysis:")
    analysis_words = 0
    for filename in ANALYSIS_FILES:
        filepath = os.path.join(ANALYSIS_DIR, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                text = f.read()
                clean = re.sub(r'\|[^\n]+\|', '', text)
                clean = re.sub(r'```[\s\S]*?```', '', clean)
                clean = re.sub(r'[#*|]', '', clean)
                words = len(clean.split())
                analysis_words += words
                print(f"  {filename}: ~{words} words")
    print(f"  Analysis total: ~{analysis_words} words")
    total_words += analysis_words

    print("\nDesign:")
    design_words = 0
    for filename in DESIGN_FILES:
        filepath = os.path.join(DESIGN_DIR, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                text = f.read()
                clean = re.sub(r'\|[^\n]+\|', '', text)
                clean = re.sub(r'```[\s\S]*?```', '', clean)
                clean = re.sub(r'[#*|]', '', clean)
                words = len(clean.split())
                design_words += words
                print(f"  {filename}: ~{words} words")
    print(f"  Design total: ~{design_words} words")
    total_words += design_words

    print(f"\n  GRAND TOTAL: ~{total_words} words")


if __name__ == '__main__':
    main()
