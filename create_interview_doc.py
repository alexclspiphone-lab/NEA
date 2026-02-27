#!/usr/bin/env python3
"""
Create a Word document containing all 9 stakeholder interview transcripts,
ordered by stakeholder type, with professional formatting.
Also includes a bibliography section at the end.
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os
import re

OUTPUT_DIR = "/Users/king/nea-project/coursework"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "NEA_Stakeholder_Interview_Transcripts.docx")

INTERVIEW_DIR = "/Users/king/nea-project/coursework/pipeline/interviews/analysis"

# Define interview order: Teachers first, then High Achievers, then Low Achievers
INTERVIEWS = [
    # Teachers
    ("01-interview-mrs-patterson.md", "Teacher"),
    ("01-interview-mr-chen.md", "Teacher"),
    ("01-interview-ms-johnson.md", "Teacher"),
    # High Achievers
    ("01-interview-priya.md", "High Achiever"),
    ("01-interview-marcus.md", "High Achiever"),
    ("01-interview-aisha.md", "High Achiever"),
    # Low Achievers
    ("01-interview-jordan.md", "Low Achiever"),
    ("01-interview-tyler.md", "Low Achiever"),
    ("01-interview-mia.md", "Low Achiever"),
]

# Group labels for section headers
GROUP_LABELS = {
    "Teacher": "Teacher Stakeholders",
    "High Achiever": "High-Achieving Student Stakeholders",
    "Low Achiever": "Lower-Achieving Student Stakeholders",
}

GROUP_DESCRIPTIONS = {
    "Teacher": "Three teachers from different subject areas were interviewed to understand how they observe students revising, what patterns of passive consumption they see, and what they believe would genuinely improve revision effectiveness.",
    "High Achiever": "Three high-achieving students were interviewed to explore whether the passive consumption problem affects students who already have strong revision systems, and what features they would need from a revision tool.",
    "Low Achiever": "Three students who struggle academically were interviewed to understand the barriers to effective revision, how passive video consumption manifests in their habits, and what kind of support they feel is missing.",
}

# Stakeholder summary table data
STAKEHOLDER_SUMMARY = [
    ("Mrs. Patterson", "Maths Teacher", "22 years", "Traditional / evidence-based", "Skeptical of passive methods; values measurable outcomes"),
    ("Mr. Chen", "CS Teacher", "8 years", "Progressive / tech-savvy", "Enthusiastic about ed-tech but critical of passive video"),
    ("Ms. Johnson", "English Teacher", "15 years", "Pragmatist", "Emphasises production over consumption"),
    ("Priya", "Year 13 Student", "Maths/Chem/Bio", "Strategic high achiever", "Multi-method system; still zones out during videos"),
    ("Marcus", "Year 13 Student", "Physics/Maths/FM", "Natural talent", "Minimal revision; videos as last resort"),
    ("Aisha", "Year 13 Student", "Bio/Chem/Psych", "Hard-working driven", "Structured but can't tell if methods work"),
    ("Jordan", "Year 12 Student", "Business/IT/Media", "Disengaged", "Barely revises; capable but unmotivated"),
    ("Tyler", "Year 12 Student", "Geog/Hist/Sociol", "Aware procrastinator", "Self-aware but can't bridge intention-action gap"),
    ("Mia", "Year 12 Student", "Eng/Sociol/H&SC", "Hard-working struggler", "Maximum effort, minimal results"),
]


def add_accent_bar(paragraph, color_hex="2563EB"):
    """Add a coloured left border (accent bar) to a paragraph."""
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = pPr.makeelement(qn('w:pBdr'), {})
    left = pBdr.makeelement(qn('w:left'), {
        qn('w:val'): 'single',
        qn('w:sz'): '24',
        qn('w:space'): '8',
        qn('w:color'): color_hex,
    })
    pBdr.append(left)
    pPr.append(pBdr)


def add_shading(paragraph, color_hex="F0F4FF"):
    """Add background shading to a paragraph."""
    pPr = paragraph._p.get_or_add_pPr()
    shd = pPr.makeelement(qn('w:shd'), {
        qn('w:val'): 'clear',
        qn('w:color'): 'auto',
        qn('w:fill'): color_hex,
    })
    pPr.append(shd)


def add_page_numbers(doc):
    """Add page numbers to the footer."""
    section = doc.sections[0]
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = p.add_run()
    fld = run._r.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'begin'})
    run._r.append(fld)
    run2 = p.add_run(' PAGE ')
    run2._r.makeelement(qn('w:instrText'), {})
    instr = run2._r.makeelement(qn('w:instrText'), {qn('xml:space'): 'preserve'})
    instr.text = ' PAGE '
    run2._r.append(instr)
    run3 = p.add_run()
    fld3 = run3._r.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'end'})
    run3._r.append(fld3)

    for run in p.runs:
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)


def clean_em_dashes(text):
    """Replace em dashes with en dashes."""
    return text.replace(' -- ', ' - ').replace('--', '-')


def parse_markdown_interview(filepath):
    """Parse a markdown interview file into structured sections."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    content = clean_em_dashes(content)

    # Extract header info
    lines = content.split('\n')
    title = ""
    role = ""
    interview_type = ""
    context = ""

    for line in lines:
        if line.startswith('# '):
            title = line[2:].strip()
        elif line.startswith('**Role:**'):
            role = line.replace('**Role:**', '').strip()
        elif line.startswith('**Type:**'):
            interview_type = line.replace('**Type:**', '').strip()
        elif line.startswith('**Interview context:**'):
            context = line.replace('**Interview context:**', '').strip()

    # Extract Q&A sections
    sections = []
    # Split by ## headers or **Q patterns
    qa_pattern = r'(?:^##\s+(?:Q(?:uestion\s+)?\d+|Notes|Interview Notes|Post-interview|Key insights).*$|^\*\*Q\d+:.*$)'
    parts = re.split(r'\n(?=(?:## |---\n\n\*\*(?:Post-interview|Key insights|Interview Notes)))', content)

    for part in parts:
        part = part.strip()
        if not part:
            continue
        # Skip the header section
        if part.startswith('# Stakeholder'):
            continue
        if part.startswith('---') and len(part) < 10:
            continue

        # Extract section header
        header_match = re.match(r'^##\s+(.+?)$', part, re.MULTILINE)
        q_match = re.match(r'^\*\*(Q\d+:.*?)\*\*$', part, re.MULTILINE)

        header = ""
        body = part

        if header_match:
            header = header_match.group(1).strip()
            body = part[header_match.end():].strip()
        elif q_match:
            header = q_match.group(1).strip()
            body = part[q_match.end():].strip()

        if body and not body.startswith('# ') and not all(c == '-' for c in body.strip()):
            # Clean markdown formatting
            body = re.sub(r'\*\[([^\]]+)\]\*', r'[\1]', body)  # *[action]* -> [action]
            body = body.replace('---', '').strip()
            if body:
                sections.append((header, body))

    return {
        'title': title,
        'role': role,
        'type': interview_type,
        'context': context,
        'sections': sections,
    }


def add_interview_to_doc(doc, interview_data, number):
    """Add a single interview transcript to the document."""
    name = interview_data['title'].replace('Stakeholder Interview: ', '')

    # Interview heading
    h = doc.add_heading(f'{number}. {name}', level=2)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
        run.font.size = Pt(16)
    add_accent_bar(h, "2563EB")

    # Info box
    info_p = doc.add_paragraph()
    add_shading(info_p, "F0F4FF")
    info_p.paragraph_format.space_before = Pt(6)
    info_p.paragraph_format.space_after = Pt(6)

    bold_run = info_p.add_run("Role: ")
    bold_run.bold = True
    bold_run.font.size = Pt(10)
    info_p.add_run(interview_data['role']).font.size = Pt(10)
    info_p.add_run("  |  ")
    bold_run2 = info_p.add_run("Type: ")
    bold_run2.bold = True
    bold_run2.font.size = Pt(10)
    info_p.add_run(interview_data['type']).font.size = Pt(10)
    if interview_data['context']:
        info_p.add_run("\n")
        bold_run3 = info_p.add_run("Context: ")
        bold_run3.bold = True
        bold_run3.font.size = Pt(10)
        info_p.add_run(interview_data['context']).font.size = Pt(10)

    # Add each section
    for header, body in interview_data['sections']:
        if header:
            # Check if it's a notes/observation section
            is_notes = any(kw in header.lower() for kw in ['notes', 'observation', 'insights', 'post-interview'])

            if is_notes:
                doc.add_paragraph()  # spacer
                notes_h = doc.add_paragraph()
                run = notes_h.add_run(header)
                run.bold = True
                run.italic = True
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
            else:
                # Question header
                q_p = doc.add_paragraph()
                q_p.paragraph_format.space_before = Pt(12)
                run = q_p.add_run(header)
                run.bold = True
                run.font.size = Pt(11)
                run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

        # Body text - split into paragraphs
        paragraphs = body.split('\n\n')
        for para_text in paragraphs:
            para_text = para_text.strip()
            if not para_text or para_text == '---':
                continue

            # Skip if it's just metadata lines
            if para_text.startswith('**Role:') or para_text.startswith('**Type:') or para_text.startswith('**Interview context:'):
                continue

            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(4)

            # Handle italic stage directions and bold/italic formatting
            parts = re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', para_text)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    r = p.add_run(part[2:-2])
                    r.bold = True
                    r.font.size = Pt(10)
                elif part.startswith('*') and part.endswith('*'):
                    r = p.add_run(part[1:-1])
                    r.italic = True
                    r.font.size = Pt(10)
                    r.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
                else:
                    r = p.add_run(part)
                    r.font.size = Pt(10)

    # Page break after each interview
    doc.add_page_break()


def create_cover_page(doc):
    """Create a professional cover page."""
    for _ in range(4):
        doc.add_paragraph()

    # Title
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title_p.add_run("Stakeholder Interview Transcripts")
    run.font.size = Pt(28)
    run.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
    run.bold = True

    # Subtitle
    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = sub_p.add_run("NEA Project: Video Learning Tool for Active Engagement")
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    # Accent line
    line_p = doc.add_paragraph()
    line_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = line_p.add_run("_" * 40)
    run.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    doc.add_paragraph()

    # Info
    info_p = doc.add_paragraph()
    info_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = info_p.add_run("Alejandro | Year 13 | OCR A-Level Computer Science")
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    # Description
    doc.add_paragraph()
    desc_p = doc.add_paragraph()
    desc_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = desc_p.add_run("9 stakeholder interviews conducted during the Analysis phase\n"
                          "3 Teachers | 3 High Achievers | 3 Lower Achievers")
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)

    doc.add_page_break()


def create_contents_page(doc):
    """Create a table of contents / overview page."""
    h = doc.add_heading("Stakeholder Overview", level=1)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
    add_accent_bar(h, "2563EB")

    intro = doc.add_paragraph()
    run = intro.add_run(
        "This document contains the full transcripts of nine stakeholder interviews "
        "conducted as part of the Analysis phase (Section 1.2 - Stakeholder Research) of the NEA project. "
        "Interviews were conducted to understand how students and teachers experience the passive "
        "consumption problem in video-based revision, and what features they believe would address it."
    )
    run.font.size = Pt(10)

    doc.add_paragraph()

    # Summary table
    table = doc.add_table(rows=1, cols=5)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    headers = ["Name", "Role", "Subject/Year", "Type", "Key Concern"]
    hdr = table.rows[0]
    for i, header_text in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        run = p.add_run(header_text)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        # Blue background
        shd = cell._tc.get_or_add_tcPr().makeelement(qn('w:shd'), {
            qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): '2563EB'
        })
        cell._tc.get_or_add_tcPr().append(shd)

    # Data rows
    for i, (name, role, subj, stype, concern) in enumerate(STAKEHOLDER_SUMMARY):
        row = table.add_row()
        for j, val in enumerate([name, role, subj, stype, concern]):
            cell = row.cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.size = Pt(8.5)
            # Alternating row colours
            if i % 2 == 0:
                shd = cell._tc.get_or_add_tcPr().makeelement(qn('w:shd'), {
                    qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): 'F0F4FF'
                })
                cell._tc.get_or_add_tcPr().append(shd)

    # Set column widths
    for row in table.rows:
        row.cells[0].width = Cm(2.5)
        row.cells[1].width = Cm(2.5)
        row.cells[2].width = Cm(3)
        row.cells[3].width = Cm(3)
        row.cells[4].width = Cm(5)

    doc.add_page_break()


def add_bibliography(doc):
    """Add a bibliography section with sources ordered by section used."""
    h = doc.add_heading("Bibliography", level=1)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
    add_accent_bar(h, "2563EB")

    intro = doc.add_paragraph()
    run = intro.add_run(
        "The following sources informed the stakeholder research process and the questions asked during interviews. "
        "They are ordered by the NEA section in which the resulting evidence was used."
    )
    run.font.size = Pt(10)
    run.italic = True

    sections = [
        ("Section 1.1 - Problem Identification", [
            ("Freesciencelessons YouTube Channel Statistics", "https://www.youtube.com/@Freesciencelessons", "Used to evidence the scale of video-based revision (900,000+ subscribers, 203M views)."),
            ("Ofcom: Online Nation Report 2024", "https://www.ofcom.org.uk/research-and-data/online-research/online-nation", "Cited for UK video consumption statistics: YouTube as second most-watched platform."),
            ("Active Learning vs. Passive Learning (HMH)", "https://www.hmhco.com/blog/active-learning-vs-passive-learning", "Referenced for active vs passive retention gap: 93% vs 79% retention, 54% test score difference."),
            ("Video engagement analytics (optimal video length research)", "https://blog.edx.org/optimal-video-length-student-engagement", "Used to evidence engagement drop-off: videos under 6 minutes maintain full engagement, 9-12 minute videos drop to ~50%."),
            ("Smartphone distraction and academic performance", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6214874/", "Cited for the 42% statistic on smartphone distraction affecting grades."),
        ]),
        ("Section 1.2 - Stakeholder Research", [
            ("Measuring actual learning versus feeling of learning (PNAS)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6765278/", "Informed interview questions about the familiarity-understanding gap and 'illusion of productivity'."),
            ("The Student Room forums", "https://www.thestudentroom.co.uk/", "Used to understand how students describe video-based revision habits ('quick revision', 'relearn')."),
        ]),
        ("Section 1.3 - Investigation of Existing Solutions", [
            ("Edpuzzle Help Center: Hold Students Accountable", "https://support.edpuzzle.com/hc/en-us/articles/360007745911", "Researched Edpuzzle's forced engagement features (Prevent Skipping, embedded questions)."),
            ("Edpuzzle Help Center: Immediate Feedback", "https://support.edpuzzle.com/hc/en-us/articles/360007545352", "Examined feedback mechanisms in closest competitor tool."),
            ("Khan Academy: Video Player Features", "https://support.khanacademy.org/hc/en-us/articles/204794840", "Compared video-exercise separation in Khan Academy to proposed integrated approach."),
            ("Seneca Learning Platform", "https://senecalearning.com/", "Evaluated UK-focused revision platform's approach to content delivery + immediate testing."),
            ("Quizlet", "https://quizlet.com/", "Assessed flashcard-based recall testing and its limitations for application-level understanding."),
            ("Anki (spaced repetition)", "https://apps.ankiweb.net/", "Evaluated spaced repetition algorithm and barrier-to-entry issues."),
            ("Forest App", "https://www.forestapp.cc/", "Assessed focus tools that address distraction but not learning verification."),
        ]),
        ("Sprint 2 Research - Enhanced Feedback", [
            ("Automatic feedback in online learning environments (systematic review)", "https://www.sciencedirect.com/science/article/pii/S2666920X21000217", "Key evidence that basic right/wrong feedback alone doesn't improve learning; elaborated feedback with hints and worked examples is significantly more effective."),
            ("Receiving Right/Wrong Feedback: Consequences for Learning", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4073309/", "Evidenced that feedback quality matters more than feedback speed - drove multi-stage feedback design."),
            ("Repairing Errors With Elaborative Feedback", "https://onlinelibrary.wiley.com/doi/10.1002/jcal.70199", "Research on strategic hints and worked examples as scaffolding for misconception repair."),
        ]),
        ("Sprint 3 Research - UI/UX & Anti-Gaming", [
            ("Color Psychology in Educational Apps", "https://www.shiftelearning.com/blog/bid/348188/6-ways-color-psychology-can-be-used-to-design-effective-elearning", "Informed the blue trust palette decision: 'Blue evokes security and reliability.'"),
            ("NN/G: Empty State Interface Design", "https://www.nngroup.com/articles/empty-state-interface-design/", "Guided onboarding and empty state design patterns for first-time users."),
            ("Kahoot Gamification Study (Frontiers in Psychology)", "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1370084/full", "Evidence for novelty decay in gamification - informed decision to avoid complex gamification."),
            ("Educational Platform Anti-Cheating (PMC systematic review)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8898996/", "Informed anti-gaming measures: answer shuffling, server-side validation, preventing skip-ahead."),
            ("Student Progress Tracking (Educational Voice)", "https://educationalvoice.co.uk/student-progress-tracking/", "Guided supportive vs punitive progress framing design decisions."),
        ]),
    ]

    for section_title, sources in sections:
        sh = doc.add_heading(section_title, level=2)
        for run in sh.runs:
            run.font.color.rgb = RGBColor(0x37, 0x41, 0x51)
            run.font.size = Pt(12)

        for title, url, usage in sources:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.left_indent = Cm(0.5)

            # Title
            run = p.add_run(title)
            run.bold = True
            run.font.size = Pt(9.5)

            # URL
            p.add_run("\n")
            url_run = p.add_run(url)
            url_run.font.size = Pt(8.5)
            url_run.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

            # Usage note
            p.add_run("\n")
            usage_run = p.add_run(usage)
            usage_run.font.size = Pt(9)
            usage_run.italic = True
            usage_run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)


def main():
    print("Creating Stakeholder Interview Transcripts document...")

    doc = Document()

    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(10)
    font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Set margins
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    # Cover page
    create_cover_page(doc)

    # Contents / overview
    create_contents_page(doc)

    # Process interviews by group
    current_group = None
    interview_num = 1

    for filename, group in INTERVIEWS:
        filepath = os.path.join(INTERVIEW_DIR, filename)
        if not os.path.exists(filepath):
            print(f"  WARNING: {filename} not found, skipping")
            continue

        # Add group section header if new group
        if group != current_group:
            current_group = group
            group_h = doc.add_heading(GROUP_LABELS[group], level=1)
            for run in group_h.runs:
                run.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
                run.font.size = Pt(20)
            add_accent_bar(group_h, "2563EB")

            # Group description
            desc_p = doc.add_paragraph()
            run = desc_p.add_run(GROUP_DESCRIPTIONS[group])
            run.font.size = Pt(10)
            run.italic = True
            run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
            doc.add_paragraph()

        # Parse and add interview
        print(f"  Processing: {filename}")
        interview_data = parse_markdown_interview(filepath)
        add_interview_to_doc(doc, interview_data, interview_num)
        interview_num += 1

    # Bibliography
    add_bibliography(doc)

    # Page numbers
    add_page_numbers(doc)

    # Save
    doc.save(OUTPUT_PATH)
    print(f"\nSaved to: {OUTPUT_PATH}")
    print(f"Total interviews: {interview_num - 1}")


if __name__ == '__main__':
    main()
