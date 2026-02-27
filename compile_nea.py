"""
Compile all NEA coursework (Analysis -> Design -> Development) into a formatted .docx
Overhauled: accent bars, better code blocks, alternating table rows, page numbers,
numbered figures, better cover page, no em dashes.
"""
import re
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

# ── Config ──────────────────────────────────────────────────────────────────
BASE = "/Users/king/nea-project/coursework"
SCREENSHOT_DIR = os.path.join(BASE, "development/screenshots")
SCREENSHOT_DIR_S1 = os.path.join(BASE, "development/screenshots/Sprint  1")
SCREENSHOT_DIR_S2 = os.path.join(BASE, "development/screenshots/Sprint 2")
SCREENSHOT_DIR_S3 = os.path.join(BASE, "development/screenshots/sprint-3")
OUTPUT = os.path.join(BASE, "NEA_Coursework_Analysis_Design_Development.docx")

# Accent colour for headings and bars (dark navy)
ACCENT = RGBColor(0x1a, 0x1a, 0x2e)
ACCENT_HEX = '1a1a2e'
# Secondary accent (blue)
BLUE_ACCENT = RGBColor(0x25, 0x63, 0xeb)
BLUE_HEX = '2563eb'
# Table header background
TABLE_HEADER_BG = '2563eb'
TABLE_HEADER_FG = 'ffffff'
TABLE_ALT_BG = 'f0f4ff'

# Global figure counter
figure_counter = 0

# Map screenshot descriptions (partial match) to (directory, filename)
SCREENSHOT_MAP = {
    # Sprint 1 (development sections 3.1-3.8)
    "Running `python database.py`": ("s1", "01-home-empty.png"),
    "home page showing the URL input": ("s1", "02-home-url-entered.png"),
    "question creation page showing": ("s1", "05-create-form-filled.png"),
    "video player page with a question pop-up appearing": ("s1", "10-watch-page.png"),
    "feedback pop-up after answering correctly": ("s1", "10-watch-page.png"),
    "feedback pop-up after a wrong answer": ("s1", "13-summary-page.png"),
    "summary page showing": ("s1", "13-summary-page.png"),
    "progress page showing two videos": ("s1", "14-progress-with-data.png"),
    "progress page showing": ("s1", "14-progress-with-data.png"),
    "app running in Chrome": ("s1", "09-home-with-video.png"),
    "same page in Firefox": ("s1", "09-home-with-video.png"),
    "create page showing the questions list": ("s1", "08-create-questions-list.png"),
    "home page with two videos": ("s1", "17-home-with-scores.png"),
    "home page showing": ("s1", "09-home-with-video.png"),
    "questions list for a video": ("s1", "08-create-questions-list.png"),
    "validation error": ("s1", "11-create-validation-error.png"),
    "progress-empty": ("s1", "12-progress-empty.png"),

    # Sprint 2 (section 3.9 - Enhanced Feedback)
    "updated question creation form showing the hint_text and worked_example": ("s2", "01-create-form-hint-fields.png"),
    "hint display after first wrong answer": ("s2", "02-first-wrong-hint-display.png"),
    "worked example display after second wrong answer": ("s2", "03-second-wrong-worked-example.png"),
    "Try Again button visible in the feedback modal": ("s2", "04-try-again-button.png"),
    "Correct after hint": ("s2", "05-correct-after-hint.png"),

    # Sprint 3 (section 3.10 - UI, CRUD, Anti-Gaming)
    "Home page before Sprint 3": ("s1", "09-home-with-video.png"),
    "Home page after Sprint 3": ("s3", "02-home-with-videos.png"),
    "Watch page modal with backdrop blur": ("s3", "06-watch-page-question.png"),
    "Responsive layout on mobile": ("s3", "12-responsive-mobile.png"),
    "create page showing the questions list with Edit and Delete": ("s3", "03-create-page-with-questions.png"),
    "edit question form pre-filled": ("s3", "04-edit-question-form.png"),
    "Home page with Delete button visible": ("s3", "02-home-with-videos.png"),
    "Submit button showing": ("s3", "07-submit-disabled.png"),
    "onboarding modal showing": ("s3", "08-onboarding-modal.png"),
    "Tooltip appearing on hover": ("s3", "09-tooltip-hover.png"),
    "Progress page showing purple": ("s3", "10-progress-badges.png"),
    "Summary page showing encouraging": ("s3", "11-summary-encouraging.png"),
    "blue trust palette": ("s3", "01-home-blue-palette.png"),
    "Browser confirmation dialog": ("s3", "05-delete-confirmation.png"),
    "Browser console showing": ("s3", "13-devtools-no-answer.png"),
    "correct_answer removed": ("s3", "13-devtools-no-answer.png"),
    "checkpoint data with correct_answer removed": ("s3", "13-devtools-no-answer.png"),
}

SECTIONS = [
    ("Section 1: Analysis", [
        os.path.join(BASE, "analysis/1-1-problem-identification.md"),
        os.path.join(BASE, "analysis/1-2-stakeholder-research.md"),
        os.path.join(BASE, "analysis/1-3-existing-solutions.md"),
        os.path.join(BASE, "analysis/1-4-proposed-features.md"),
        os.path.join(BASE, "analysis/1-5-hw-sw-requirements.md"),
        os.path.join(BASE, "analysis/1-6-success-criteria.md"),
        os.path.join(BASE, "analysis/1-7-limitations.md"),
    ]),
    ("Section 2: Design", [
        os.path.join(BASE, "design/2-1-system-overview.md"),
        os.path.join(BASE, "design/2-2-database-design.md"),
        os.path.join(BASE, "design/2-3-key-algorithms.md"),
        os.path.join(BASE, "design/2-4-ui-design.md"),
        os.path.join(BASE, "design/2-5-data-structures.md"),
        os.path.join(BASE, "design/2-6-test-strategy.md"),
    ]),
    ("Section 3: Development", [
        os.path.join(BASE, "development/3-1-database-setup.md"),
        os.path.join(BASE, "development/3-2-video-entry.md"),
        os.path.join(BASE, "development/3-3-question-creation.md"),
        os.path.join(BASE, "development/3-4-video-playback.md"),
        os.path.join(BASE, "development/3-5-answer-submission.md"),
        os.path.join(BASE, "development/3-6-session-summary.md"),
        os.path.join(BASE, "development/3-7-progress-tracking.md"),
        os.path.join(BASE, "development/3-8-testing-polish.md"),
        os.path.join(BASE, "development/3-9-enhanced-feedback.md"),
        os.path.join(BASE, "development/3-10-sprint-3-ui-crud-antigaming.md"),
    ]),
]


def get_screenshot_dir(tag):
    """Map a directory tag to the actual filesystem path."""
    return {
        "s1": SCREENSHOT_DIR_S1,
        "s2": SCREENSHOT_DIR_S2,
        "s3": SCREENSHOT_DIR_S3,
    }.get(tag, SCREENSHOT_DIR)


def clean_em_dashes(text):
    """Replace em dashes with en dashes in text."""
    return text.replace(' -- ', ' - ').replace('--', '-')


def add_accent_bar(paragraph, colour_hex=ACCENT_HEX):
    """Add a coloured bottom border to a heading paragraph."""
    pPr = paragraph._element.get_or_add_pPr()
    pBdr = pPr.makeelement(qn('w:pBdr'), {})
    bottom = pBdr.makeelement(qn('w:bottom'), {
        qn('w:val'): 'single',
        qn('w:sz'): '12',
        qn('w:space'): '4',
        qn('w:color'): colour_hex,
    })
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_shading(element, fill_colour):
    """Add background shading to a paragraph or cell element."""
    pPr = element.get_or_add_pPr() if hasattr(element, 'get_or_add_pPr') else element
    shd = pPr.makeelement(qn('w:shd'), {
        qn('w:val'): 'clear',
        qn('w:color'): 'auto',
        qn('w:fill'): fill_colour,
    })
    pPr.append(shd)


def setup_styles(doc):
    """Set up document styles for consistent formatting."""
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.15

    # Heading styles with accent colours
    for level in range(1, 5):
        hstyle = doc.styles[f'Heading {level}']
        hstyle.font.name = 'Calibri'
        if level == 1:
            hstyle.font.size = Pt(22)
            hstyle.font.color.rgb = ACCENT
            hstyle.font.bold = True
            hstyle.paragraph_format.space_before = Pt(28)
            hstyle.paragraph_format.space_after = Pt(14)
        elif level == 2:
            hstyle.font.size = Pt(16)
            hstyle.font.color.rgb = BLUE_ACCENT
            hstyle.paragraph_format.space_before = Pt(20)
            hstyle.paragraph_format.space_after = Pt(10)
        elif level == 3:
            hstyle.font.size = Pt(13)
            hstyle.font.color.rgb = ACCENT
            hstyle.paragraph_format.space_before = Pt(14)
            hstyle.paragraph_format.space_after = Pt(6)
        else:
            hstyle.font.size = Pt(11)
            hstyle.font.bold = True
            hstyle.font.color.rgb = ACCENT
            hstyle.paragraph_format.space_before = Pt(10)
            hstyle.paragraph_format.space_after = Pt(4)

    # Code block style - darker background with border
    styles = doc.styles
    if 'Code' not in [s.name for s in styles]:
        code_style = styles.add_style('Code', WD_STYLE_TYPE.PARAGRAPH)
        code_style.font.name = 'Consolas'
        code_style.font.size = Pt(8.5)
        code_style.font.color.rgb = RGBColor(0x1f, 0x29, 0x37)
        code_style.paragraph_format.space_before = Pt(4)
        code_style.paragraph_format.space_after = Pt(4)
        code_style.paragraph_format.line_spacing = 1.0
        code_style.paragraph_format.left_indent = Cm(0.3)
        code_style.paragraph_format.right_indent = Cm(0.3)
        # Darker grey background
        add_shading(code_style.paragraph_format._element, 'f0f2f5')

    # Inline code character style
    if 'Code Char' not in [s.name for s in styles]:
        code_char = styles.add_style('Code Char', WD_STYLE_TYPE.CHARACTER)
        code_char.font.name = 'Consolas'
        code_char.font.size = Pt(9)

    # Caption style for figures
    if 'Figure Caption' not in [s.name for s in styles]:
        cap_style = styles.add_style('Figure Caption', WD_STYLE_TYPE.PARAGRAPH)
        cap_style.font.name = 'Calibri'
        cap_style.font.size = Pt(9)
        cap_style.font.italic = True
        cap_style.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
        cap_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap_style.paragraph_format.space_before = Pt(4)
        cap_style.paragraph_format.space_after = Pt(12)


def add_page_numbers(doc):
    """Add page numbers to the footer of all sections."""
    for section in doc.sections:
        footer = section.footer
        footer.is_linked_to_previous = False
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)

        # Add page number field
        run = p.add_run()
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

        fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
        run._element.append(fldChar1)
        instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
        run._element.append(instrText)
        fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
        run._element.append(fldChar2)


def add_formatted_runs(paragraph, text):
    """Parse markdown inline formatting and add runs to paragraph."""
    text = clean_em_dashes(text)
    pattern = r'(\*\*(.+?)\*\*|\*(.+?)\*|`([^`]+?)`|\[([^\]]+)\]\([^\)]+\))'

    last_end = 0
    for match in re.finditer(pattern, text):
        if match.start() > last_end:
            paragraph.add_run(text[last_end:match.start()])

        if match.group(2):  # **bold**
            run = paragraph.add_run(match.group(2))
            run.bold = True
        elif match.group(3):  # *italic*
            run = paragraph.add_run(match.group(3))
            run.italic = True
        elif match.group(4):  # `code`
            run = paragraph.add_run(match.group(4))
            run.font.name = 'Consolas'
            run.font.size = Pt(9)
            # Light background for inline code
            shd = run._element.makeelement(qn('w:shd'), {
                qn('w:val'): 'clear',
                qn('w:color'): 'auto',
                qn('w:fill'): 'f0f2f5',
            })
            rPr = run._element.get_or_add_rPr()
            rPr.append(shd)
        elif match.group(5):  # [link text](url)
            run = paragraph.add_run(match.group(5))
            run.italic = True

        last_end = match.end()

    if last_end < len(text):
        paragraph.add_run(text[last_end:])


def find_screenshot(desc):
    """Try to find a screenshot file by description matching."""
    # Check the manual mapping first
    for key, value in SCREENSHOT_MAP.items():
        if key.lower() in desc.lower():
            if isinstance(value, tuple):
                tag, filename = value
                dir_path = get_screenshot_dir(tag)
            else:
                filename = value
                dir_path = SCREENSHOT_DIR_S1

            path = os.path.join(dir_path, filename)
            if os.path.exists(path):
                return path
            # Also check root screenshot dir
            path2 = os.path.join(SCREENSHOT_DIR, filename)
            if os.path.exists(path2):
                return path2

    # Try exact filename match in all directories
    fname_match = re.search(r'(\d+-[\w-]+\.png)', desc)
    if fname_match:
        for d in [SCREENSHOT_DIR_S1, SCREENSHOT_DIR_S2, SCREENSHOT_DIR_S3, SCREENSHOT_DIR]:
            if os.path.exists(d):
                path = os.path.join(d, fname_match.group(1))
                if os.path.exists(path):
                    return path
    return None


def add_screenshot_or_placeholder(doc, text):
    """Handle [Screenshot: ...] references with numbered figures."""
    global figure_counter
    desc = text.strip().strip('[]').strip('*')
    clean_desc = desc.replace('Screenshot: ', '').replace('Figure ', 'Figure ')

    img_path = find_screenshot(desc)
    if img_path:
        try:
            figure_counter += 1
            doc.add_picture(img_path, width=Inches(5.5))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            last_paragraph.paragraph_format.space_before = Pt(8)

            # Numbered caption
            cap = doc.add_paragraph(style='Figure Caption')
            cap_run = cap.add_run(f'Figure {figure_counter}: ')
            cap_run.bold = True
            cap_run.font.size = Pt(9)
            cap_run.font.italic = True
            cap_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
            cap_run2 = cap.add_run(clean_desc)
            cap_run2.font.size = Pt(9)
            cap_run2.font.italic = True
            cap_run2.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
            return
        except Exception:
            pass

    # Placeholder
    figure_counter += 1
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)

    run = p.add_run(f"\n[ Figure {figure_counter}: {clean_desc} ]\n")
    run.font.size = Pt(10)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    add_shading(p._element, 'EEEEEE')


def parse_table(lines):
    """Parse markdown table lines into rows of cells."""
    rows = []
    for line in lines:
        line = line.strip()
        if line.startswith('|') and not re.match(r'^\|[\s\-:|]+\|$', line):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            rows.append(cells)
    return rows


def add_table(doc, rows):
    """Add a formatted table with header styling and alternating row colours."""
    if not rows:
        return

    num_cols = len(rows[0])
    table = doc.add_table(rows=len(rows), cols=num_cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, row_data in enumerate(rows):
        for j, cell_text in enumerate(row_data):
            if j < num_cols:
                cell = table.rows[i].cells[j]
                cell.text = ''
                p = cell.paragraphs[0]
                add_formatted_runs(p, clean_em_dashes(cell_text))

                # Style cells
                for run in p.runs:
                    run.font.size = Pt(9)
                    run.font.name = 'Calibri'

                if i == 0:
                    # Header row: blue background, white bold text
                    for run in p.runs:
                        run.bold = True
                        run.font.color.rgb = RGBColor(0xff, 0xff, 0xff)
                    tc = cell._element
                    tcPr = tc.get_or_add_tcPr()
                    shd = tcPr.makeelement(qn('w:shd'), {
                        qn('w:val'): 'clear',
                        qn('w:color'): 'auto',
                        qn('w:fill'): TABLE_HEADER_BG,
                    })
                    tcPr.append(shd)
                elif i % 2 == 0:
                    # Alternating row colour (light blue)
                    tc = cell._element
                    tcPr = tc.get_or_add_tcPr()
                    shd = tcPr.makeelement(qn('w:shd'), {
                        qn('w:val'): 'clear',
                        qn('w:color'): 'auto',
                        qn('w:fill'): TABLE_ALT_BG,
                    })
                    tcPr.append(shd)

    doc.add_paragraph()  # spacer


def process_markdown_file(doc, filepath):
    """Process a single markdown file and add its content to the document."""
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    in_code_block = False
    code_lines = []
    code_lang = ''
    table_lines = []
    in_table = False

    while i < len(lines):
        line = lines[i]
        stripped = line.rstrip('\n')

        # Code blocks
        if stripped.startswith('```'):
            if not in_code_block:
                if in_table and table_lines:
                    add_table(doc, parse_table(table_lines))
                    table_lines = []
                    in_table = False

                in_code_block = True
                code_lang = stripped[3:].strip()
                code_lines = []
            else:
                code_text = '\n'.join(code_lines)
                if code_text.strip():
                    # Add language label if present
                    if code_lang:
                        lang_p = doc.add_paragraph()
                        lang_run = lang_p.add_run(code_lang)
                        lang_run.font.size = Pt(8)
                        lang_run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
                        lang_run.font.name = 'Consolas'
                        lang_p.paragraph_format.space_after = Pt(0)
                        lang_p.paragraph_format.space_before = Pt(8)

                    p = doc.add_paragraph(style='Code')
                    run = p.add_run(clean_em_dashes(code_text))
                    run.font.name = 'Consolas'
                    run.font.size = Pt(8.5)
                    run.font.color.rgb = RGBColor(0x1f, 0x29, 0x37)

                    # Add subtle left border to code blocks
                    pPr = p._element.get_or_add_pPr()
                    pBdr = pPr.makeelement(qn('w:pBdr'), {})
                    left = pBdr.makeelement(qn('w:left'), {
                        qn('w:val'): 'single',
                        qn('w:sz'): '8',
                        qn('w:space'): '8',
                        qn('w:color'): BLUE_HEX,
                    })
                    pBdr.append(left)
                    pPr.append(pBdr)

                in_code_block = False
                code_lines = []
            i += 1
            continue

        if in_code_block:
            code_lines.append(stripped)
            i += 1
            continue

        # Tables
        if stripped.startswith('|'):
            if not in_table:
                in_table = True
                table_lines = []
            table_lines.append(stripped)
            i += 1
            continue
        elif in_table:
            add_table(doc, parse_table(table_lines))
            table_lines = []
            in_table = False

        # Empty lines
        if not stripped:
            i += 1
            continue

        # Screenshot/Figure placeholders
        if re.match(r'^\[Screenshot:', stripped) or re.match(r'^\*?\[Figure', stripped):
            add_screenshot_or_placeholder(doc, stripped)
            i += 1
            continue

        # Headings
        heading_match = re.match(r'^(#{1,4})\s+(.*)', stripped)
        if heading_match:
            level = len(heading_match.group(1))
            text = clean_em_dashes(heading_match.group(2).strip())
            heading = doc.add_heading(text, level=level)

            # Add accent bar under H1 and H2
            if level <= 2:
                colour = ACCENT_HEX if level == 1 else BLUE_HEX
                add_accent_bar(heading, colour)

            i += 1
            continue

        # Bullet lists
        list_match = re.match(r'^(\s*)[*\-]\s+(.*)', stripped)
        if list_match:
            indent = len(list_match.group(1))
            text = list_match.group(2)
            p = doc.add_paragraph(style='List Bullet')
            add_formatted_runs(p, text)
            if indent >= 2:
                p.paragraph_format.left_indent = Cm(1.5)
            i += 1
            continue

        # Numbered lists
        num_match = re.match(r'^(\s*)\d+\.\s+(.*)', stripped)
        if num_match:
            text = num_match.group(2)
            p = doc.add_paragraph(style='List Number')
            add_formatted_runs(p, text)
            i += 1
            continue

        # Horizontal rules
        if re.match(r'^---+$', stripped):
            i += 1
            continue

        # Regular paragraphs
        para_text = stripped
        p = doc.add_paragraph()
        add_formatted_runs(p, para_text)

        i += 1

    # Flush remaining table
    if in_table and table_lines:
        add_table(doc, parse_table(table_lines))


def add_cover_page(doc):
    """Add a professional cover page with accent bar."""
    for _ in range(5):
        doc.add_paragraph()

    # Accent line
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p._element.get_or_add_pPr()
    pBdr = pPr.makeelement(qn('w:pBdr'), {})
    bottom = pBdr.makeelement(qn('w:bottom'), {
        qn('w:val'): 'single',
        qn('w:sz'): '24',
        qn('w:space'): '8',
        qn('w:color'): BLUE_HEX,
    })
    pBdr.append(bottom)
    pPr.append(pBdr)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('OCR A-Level Computer Science')
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    run.font.name = 'Calibri'

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Non-Exam Assessment (NEA)')
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    run.font.name = 'Calibri'

    doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Active Revision')
    run.font.size = Pt(32)
    run.bold = True
    run.font.color.rgb = ACCENT
    run.font.name = 'Calibri'

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('A Video Learning Tool for Active Engagement')
    run.font.size = Pt(15)
    run.font.color.rgb = BLUE_ACCENT
    run.font.name = 'Calibri'

    # Another accent line
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p._element.get_or_add_pPr()
    pBdr = pPr.makeelement(qn('w:pBdr'), {})
    top = pBdr.makeelement(qn('w:top'), {
        qn('w:val'): 'single',
        qn('w:sz'): '24',
        qn('w:space'): '8',
        qn('w:color'): BLUE_HEX,
    })
    pBdr.append(top)
    pPr.append(pBdr)

    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Alejandro')
    run.font.size = Pt(14)
    run.font.name = 'Calibri'
    run.font.color.rgb = ACCENT

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Year 13')
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    run.font.name = 'Calibri'

    doc.add_page_break()


def add_table_of_contents(doc):
    """Add a table of contents page with accent styling."""
    heading = doc.add_heading('Table of Contents', level=1)
    add_accent_bar(heading, ACCENT_HEX)

    toc_items = [
        ("Section 1: Analysis", [
            "1.1 Problem Identification",
            "1.2 Stakeholder Research",
            "1.3 Investigation of Existing Solutions",
            "1.4 Proposed Features",
            "1.5 Hardware and Software Requirements",
            "1.6 Success Criteria",
            "1.7 Limitations of the Proposed Solution",
        ]),
        ("Section 2: Design", [
            "2.1 System Overview and Decomposition",
            "2.2 Database Design",
            "2.3 Key Algorithms",
            "2.4 UI Design",
            "2.5 Data Structures and Validation",
            "2.6 Test Strategy",
        ]),
        ("Section 3: Development", [
            "3.1 Database Setup",
            "3.2 Video Entry",
            "3.3 Question Creation",
            "3.4 Video Playback and Checkpoint Synchronisation",
            "3.5 Answer Submission and Evaluation",
            "3.6 Session Summary",
            "3.7 Progress Tracking",
            "3.8 Testing and Polish (Sprint 1)",
            "3.9 Enhanced Feedback (Sprint 2)",
            "3.10 UI, CRUD, and Anti-Gaming (Sprint 3)",
        ]),
    ]

    for section_title, subsections in toc_items:
        p = doc.add_paragraph()
        run = p.add_run(section_title)
        run.bold = True
        run.font.size = Pt(12)
        run.font.color.rgb = ACCENT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(2)

        for sub in subsections:
            p = doc.add_paragraph()
            run = p.add_run(f"    {sub}")
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
            p.paragraph_format.space_after = Pt(2)

    doc.add_page_break()


def main():
    global figure_counter
    figure_counter = 0

    doc = Document()

    # Page setup
    section = doc.sections[0]
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

    setup_styles(doc)
    add_cover_page(doc)
    add_table_of_contents(doc)

    placeholder_count = 0
    screenshot_count = 0

    for section_title, files in SECTIONS:
        # Section divider with accent bar
        heading = doc.add_heading(section_title, level=1)
        add_accent_bar(heading, ACCENT_HEX)

        for filepath in files:
            if not os.path.exists(filepath):
                p = doc.add_paragraph()
                run = p.add_run(f"[FILE NOT FOUND: {filepath}]")
                run.font.color.rgb = RGBColor(0xFF, 0x00, 0x00)
                continue

            process_markdown_file(doc, filepath)

        doc.add_page_break()

    # Add page numbers after all content
    add_page_numbers(doc)

    doc.save(OUTPUT)
    print(f"Document saved to: {OUTPUT}")
    print(f"Total files processed: {sum(len(f) for _, f in SECTIONS)}")
    print(f"Total figures: {figure_counter}")

    # Count screenshots found vs placeholders
    found = 0
    placeholders = 0
    for para in doc.paragraphs:
        if para.text.strip().startswith('[ Figure') and 'PLACEHOLDER' not in para.text:
            if ']' in para.text:
                placeholders += 1
        if para.style and para.style.name == 'Figure Caption':
            found += 1

    # Check for remaining em dashes
    em_dash_count = 0
    for para in doc.paragraphs:
        if ' -- ' in para.text:
            em_dash_count += 1

    print(f"\nScreenshots embedded: ~{found}")
    print(f"Remaining em dashes in paragraphs: {em_dash_count}")


if __name__ == '__main__':
    main()
