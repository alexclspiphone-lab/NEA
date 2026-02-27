#!/usr/bin/env python3
"""
Create an Excel spreadsheet with tables, visual findings, and graphical evidence
that aided decision-making throughout the NEA project. Sectioned by NEA document sections.
Includes a bibliography sheet at the end.
"""

import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.utils import get_column_letter
import os

OUTPUT_PATH = "/Users/king/nea-project/coursework/NEA_Evidence_Findings.xlsx"

# Colour constants
BLUE_HEADER = PatternFill(start_color="2563EB", end_color="2563EB", fill_type="solid")
LIGHT_BLUE = PatternFill(start_color="F0F4FF", end_color="F0F4FF", fill_type="solid")
GREEN_FILL = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
RED_FILL = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")
AMBER_FILL = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
WHITE_FONT = Font(color="FFFFFF", bold=True, size=10)
HEADER_FONT = Font(bold=True, size=10, color="1F2937")
BODY_FONT = Font(size=9.5, color="374151")
TITLE_FONT = Font(bold=True, size=14, color="1E40AF")
SUBTITLE_FONT = Font(bold=True, size=11, color="2563EB")
THIN_BORDER = Border(
    left=Side(style='thin', color='D1D5DB'),
    right=Side(style='thin', color='D1D5DB'),
    top=Side(style='thin', color='D1D5DB'),
    bottom=Side(style='thin', color='D1D5DB'),
)
WRAP = Alignment(wrap_text=True, vertical='top')


def style_header_row(ws, row, cols, fill=BLUE_HEADER, font=WHITE_FONT):
    """Apply header styling to a row."""
    for col in range(1, cols + 1):
        cell = ws.cell(row=row, column=col)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(wrap_text=True, vertical='center')
        cell.border = THIN_BORDER


def style_data_row(ws, row, cols, alt=False):
    """Apply data row styling."""
    for col in range(1, cols + 1):
        cell = ws.cell(row=row, column=col)
        if alt:
            cell.fill = LIGHT_BLUE
        cell.font = BODY_FONT
        cell.alignment = WRAP
        cell.border = THIN_BORDER


def add_title(ws, row, text, merge_cols=6):
    """Add a section title."""
    cell = ws.cell(row=row, column=1, value=text)
    cell.font = TITLE_FONT
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=merge_cols)
    return row + 1


def add_subtitle(ws, row, text, merge_cols=6):
    """Add a subtitle."""
    cell = ws.cell(row=row, column=1, value=text)
    cell.font = SUBTITLE_FONT
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=merge_cols)
    return row + 1


def add_note(ws, row, text, merge_cols=6):
    """Add an italic note."""
    cell = ws.cell(row=row, column=1, value=text)
    cell.font = Font(italic=True, size=9, color="6B7280")
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=merge_cols)
    return row + 1


def create_sheet_1_1(wb):
    """Section 1.1 - Problem Identification Evidence."""
    ws = wb.active
    ws.title = "1.1 Problem Identification"
    ws.sheet_properties.tabColor = "2563EB"

    row = 1
    row = add_title(ws, row, "Section 1.1 - Problem Identification: Evidence Base")
    row = add_note(ws, row, "Data and statistics that evidenced the passive consumption problem in video-based revision.")
    row += 1

    # Table 1: Key Statistics
    row = add_subtitle(ws, row, "Key Statistics Used in Problem Identification")
    row += 1

    headers = ["Statistic", "Value", "Source", "How Used in NEA"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 4)
    row += 1

    stats = [
        ("Freesciencelessons subscribers", "900,000+", "YouTube channel data", "Evidenced scale of video-based revision among UK students"),
        ("Freesciencelessons total views", "203 million", "YouTube channel data", "Showed massive consumption of revision video content"),
        ("Active vs passive retention", "93% vs 79%", "HMH Active Learning Research", "Quantified the retention gap between active and passive learning"),
        ("Active vs passive test scores", "70% vs 45% (54% gap)", "HMH Active Learning Research", "Evidenced that passive learners score significantly lower"),
        ("Video engagement drop-off", "~50% at 9-12 min", "edX research on video length", "Showed engagement halves during typical revision video length"),
        ("Optimal video length", "Under 6 minutes", "edX research on video length", "Contrasted with typical 10-15 min revision videos"),
        ("Smartphone distraction impact", "42% of teenagers", "PMC research study", "Evidenced competing attention from devices during revision"),
        ("Average daily social media use", "~3 hours", "Ofcom Online Nation Report", "Showed scale of passive consumption habit students bring to revision"),
        ("YouTube UK ranking", "2nd most-watched platform", "Ofcom Online Nation Report", "Established YouTube as primary revision content source"),
        ("16-24 year olds watching learning videos", "46%", "Ofcom Online Nation Report", "Quantified how many young people use video for learning"),
    ]

    for i, (stat, val, source, usage) in enumerate(stats):
        for j, v in enumerate([stat, val, source, usage], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 4, alt=(i % 2 == 0))
        row += 1

    # Set column widths
    ws.column_dimensions['A'].width = 35
    ws.column_dimensions['B'].width = 22
    ws.column_dimensions['C'].width = 30
    ws.column_dimensions['D'].width = 50

    # Add chart for active vs passive comparison
    row += 2
    row = add_subtitle(ws, row, "Active vs Passive Learning - Visual Comparison")
    row += 1

    # Chart data
    ws.cell(row=row, column=1, value="Metric")
    ws.cell(row=row, column=2, value="Active Learning")
    ws.cell(row=row, column=3, value="Passive Learning")
    style_header_row(ws, row, 3)
    row += 1

    chart_data = [
        ("Retention Rate (%)", 93, 79),
        ("Average Test Score (%)", 70, 45),
        ("Engagement at 10 min (%)", 85, 50),
    ]

    chart_start = row
    for metric, active, passive in chart_data:
        ws.cell(row=row, column=1, value=metric)
        ws.cell(row=row, column=2, value=active)
        ws.cell(row=row, column=3, value=passive)
        style_data_row(ws, row, 3)
        row += 1

    # Create bar chart
    chart = BarChart()
    chart.type = "col"
    chart.title = "Active vs Passive Learning Outcomes"
    chart.y_axis.title = "Percentage (%)"
    chart.x_axis.title = None
    chart.style = 10
    chart.width = 18
    chart.height = 12

    cats = Reference(ws, min_col=1, min_row=chart_start, max_row=chart_start + 2)
    data = Reference(ws, min_col=2, max_col=3, min_row=chart_start - 1, max_row=chart_start + 2)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)

    # Colour the series
    chart.series[0].graphicalProperties.solidFill = "2563EB"  # Blue for active
    chart.series[1].graphicalProperties.solidFill = "EF4444"  # Red for passive

    ws.add_chart(chart, f"A{row + 1}")

    return ws


def create_sheet_1_2(wb):
    """Section 1.2 - Stakeholder Research Findings."""
    ws = wb.create_sheet("1.2 Stakeholder Research")
    ws.sheet_properties.tabColor = "10B981"

    row = 1
    row = add_title(ws, row, "Section 1.2 - Stakeholder Research: Cross-Cutting Findings")
    row = add_note(ws, row, "Organised thematic findings from 9 stakeholder interviews that drove NEA design decisions.")
    row += 1

    # Theme 1: Familiarity-Understanding Gap (Universal)
    row = add_subtitle(ws, row, "Theme 1: The Familiarity-Understanding Gap (9/9 stakeholders)")
    row += 1

    headers = ["Stakeholder", "Type", "Key Quote", "Implication for Tool"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 4)
    row += 1

    fam_data = [
        ("Mrs. Patterson", "Teacher", "\"They confuse familiarity with understanding.\"", "Tool must test application, not just recognition"),
        ("Mr. Chen", "Teacher", "\"Confused exposure with understanding... videos make this worse because they're so seductive.\"", "Forced engagement during video, not optional"),
        ("Ms. Johnson", "Teacher", "\"Students have become really good at looking like they're revising without doing the hard cognitive work.\"", "Questions must require genuine thought"),
        ("Priya", "High Achiever", "\"I can mistake 'feeling like I've studied' with 'actually being ready'.\"", "Even disciplined students need comprehension checks"),
        ("Marcus", "High Achiever", "\"I'd memorised the procedures but hadn't understood it deeply enough to apply it.\"", "Application questions, not procedure recall"),
        ("Aisha", "High Achiever", "\"I was watching it, I thought I was learning, but then... absorbed nothing.\"", "Real-time feedback during video consumption"),
        ("Jordan", "Low Achiever", "\"Feel like I've learned it, then two days later... I've got nothing.\"", "Must address temporary familiarity"),
        ("Tyler", "Low Achiever", "\"Temporary familiarity - you feel like you know it because you just heard it.\"", "Forces engagement at point of consumption"),
        ("Mia", "Low Achiever", "\"It'll make sense while I'm watching it... but then afterwards, I couldn't explain it.\"", "Must check understanding in real-time"),
    ]

    for i, (name, stype, quote, impl) in enumerate(fam_data):
        for j, v in enumerate([name, stype, quote, impl], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 4, alt=(i % 2 == 0))
        row += 1

    row += 2

    # Theme 2: Forced Engagement Convergence
    row = add_subtitle(ws, row, "Theme 2: Independent Convergence on 'Forced Engagement' (7/9 stakeholders)")
    row = add_note(ws, row, "Without being prompted, 7 of 9 stakeholders independently described the proposed tool concept.")
    row += 1

    headers2 = ["Stakeholder", "Type", "What They Described (Unprompted)", "Alignment With Tool"]
    for i, h in enumerate(headers2, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 4)
    row += 1

    forced_data = [
        ("Mr. Chen", "Teacher", "\"Every few minutes, the video stops. You have to answer a question.\"", "Exact description of checkpoint system"),
        ("Priya", "High Achiever", "\"Forced engagement... making me stop and think deeply.\"", "Validates forced pause approach"),
        ("Marcus", "High Achiever", "\"If you're zoning out, it pauses and asks you something.\"", "Describes attention check mechanism"),
        ("Aisha", "High Achiever", "\"If the video stopped and asked me a question... that would force me to engage.\"", "Direct validation of core feature"),
        ("Tyler", "Low Achiever", "\"What if it just... stopped? And went 'right, what did I just say?'\"", "Perfect articulation of tool concept"),
        ("Mia", "Low Achiever", "\"If it stopped me halfway through and said 'okay, explain what you just watched'.\"", "Validates comprehension check approach"),
        ("Jordan", "Low Achiever", "\"If something pops up asking you a question, that'd force you to pay attention.\"", "Even disengaged students see value"),
    ]

    for i, (name, stype, quote, align) in enumerate(forced_data):
        for j, v in enumerate([name, stype, quote, align], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 4, alt=(i % 2 == 0))
        row += 1

    row += 2

    # Theme 3: Real-time feedback gap
    row = add_subtitle(ws, row, "Theme 3: Real-Time Feedback Gap")
    row = add_note(ws, row, "Students cannot tell during revision whether it's working - they only find out at the exam.")
    row += 1

    for i, h in enumerate(["Stakeholder", "Key Quote", "Impact"], 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 3)
    row += 1

    feedback_data = [
        ("Priya", "\"It's really hard to know if what you're doing is actually working.\"", "Needs verified comprehension, not just time-on-task"),
        ("Aisha", "\"I can't tell if it's effective until the actual exam, and by then it's too late.\"", "Immediate feedback during revision is essential"),
        ("Tyler", "\"Effort into a void\" - no proof revision is working", "Tool must show measurable progress"),
        ("Mia", "\"I wish there was something that told me during revision, not after.\"", "THE defining quote for the tool's purpose"),
    ]

    for i, (name, quote, impact) in enumerate(feedback_data):
        for j, v in enumerate([name, quote, impact], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 3, alt=(i % 2 == 0))
        row += 1

    row += 2

    # Stakeholder convergence pie chart
    row = add_subtitle(ws, row, "Stakeholder Feature Request Convergence")
    row += 1

    ws.cell(row=row, column=1, value="Feature")
    ws.cell(row=row, column=2, value="Stakeholders Requesting")
    style_header_row(ws, row, 2)
    row += 1

    pie_data = [
        ("Forced video pausing", 7),
        ("Application-level questions", 8),
        ("Real-time feedback", 6),
        ("Progress tracking", 5),
        ("Simple to use", 6),
        ("No judgment / supportive tone", 4),
    ]

    pie_start = row
    for feat, count in pie_data:
        ws.cell(row=row, column=1, value=feat)
        ws.cell(row=row, column=2, value=count)
        style_data_row(ws, row, 2)
        row += 1

    chart = BarChart()
    chart.type = "col"
    chart.title = "Features Requested by Stakeholders (out of 9)"
    chart.y_axis.title = "Number of stakeholders"
    chart.y_axis.scaling.max = 9
    chart.style = 10
    chart.width = 18
    chart.height = 12

    cats = Reference(ws, min_col=1, min_row=pie_start, max_row=pie_start + len(pie_data) - 1)
    data = Reference(ws, min_col=2, min_row=pie_start - 1, max_row=pie_start + len(pie_data) - 1)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.series[0].graphicalProperties.solidFill = "2563EB"

    ws.add_chart(chart, f"D{pie_start}")

    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['C'].width = 55
    ws.column_dimensions['D'].width = 45


def create_sheet_1_3(wb):
    """Section 1.3 - Existing Solutions Comparison."""
    ws = wb.create_sheet("1.3 Existing Solutions")
    ws.sheet_properties.tabColor = "F59E0B"

    row = 1
    row = add_title(ws, row, "Section 1.3 - Existing Solutions: Gap Analysis", merge_cols=8)
    row = add_note(ws, row, "Comparison of existing tools against 6 stakeholder-derived constraints.", merge_cols=8)
    row += 1

    # Main comparison table
    row = add_subtitle(ws, row, "Existing Solutions vs Stakeholder Constraints", merge_cols=8)
    row += 1

    headers = ["Tool", "Forces Engagement", "Video Integration", "Application Testing",
               "Real-Time Feedback", "Student-Directed", "Simple to Use", "Overall Gap"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 8)
    row += 1

    # Rating: Yes, No, Partial, Weak
    tools = [
        ("YouTube", "No", "Yes (IS the video)", "No", "No", "Yes", "Yes", "No engagement or assessment"),
        ("Khan Academy", "No", "Own content only", "Yes (exercises)", "Yes (exercises)", "Yes", "Yes", "Video and exercises separated"),
        ("Quizlet", "No", "No", "No (recall only)", "Yes", "Yes", "Yes", "Separate modality; recall only"),
        ("Anki", "No", "No", "No (recall only)", "Partial (self-assessed)", "Yes", "No (steep learning curve)", "Complex setup; no video"),
        ("Seneca", "Partial", "No (text-based)", "Weak (mostly recall)", "Partial", "Yes", "Yes", "Not a video tool"),
        ("Edpuzzle", "Yes", "Yes (teacher only)", "Weak (MCQ only)", "Partial (MCQ only)", "No (teacher-dependent)", "Partial", "Teacher-controlled; not student-directed"),
        ("Forest", "No (focus only)", "No", "No", "No", "Yes", "Yes", "Addresses distraction, not learning"),
        ("PROPOSED TOOL", "Yes (forced pause)", "Yes (any YouTube)", "Yes (short answer)", "Yes (immediate)", "Yes", "Yes", "Fills the identified gap"),
    ]

    for i, (tool, *ratings, gap) in enumerate(tools):
        ws.cell(row=row, column=1, value=tool)
        for j, rating in enumerate(ratings, 2):
            cell = ws.cell(row=row, column=j, value=rating)
            if rating.startswith("Yes"):
                cell.fill = GREEN_FILL
            elif rating.startswith("No"):
                cell.fill = RED_FILL
            elif rating.startswith("Partial") or rating.startswith("Weak"):
                cell.fill = AMBER_FILL
        ws.cell(row=row, column=8, value=gap)

        # Highlight proposed tool row
        if tool == "PROPOSED TOOL":
            for j in range(1, 9):
                cell = ws.cell(row=row, column=j)
                cell.font = Font(bold=True, size=9.5, color="1E40AF")
        else:
            style_data_row(ws, row, 8, alt=(i % 2 == 0))
        row += 1

    row += 2

    # The Edpuzzle gap explanation
    row = add_subtitle(ws, row, "The Edpuzzle Gap: Most Significant Finding", merge_cols=8)
    row += 1

    gap_text = (
        "Edpuzzle comes closest to the proposed solution but is fundamentally a classroom tool. "
        "A student revising independently at 9pm with a random YouTube video cannot use it. "
        "The teacher must create the lesson, assign it to a class, and monitor responses. "
        "This architectural limitation means the bridge between Edpuzzle's approach (questions in videos) "
        "and the student's reality (independent revision from YouTube) does not exist. "
        "This is the central gap the proposed tool fills."
    )
    cell = ws.cell(row=row, column=1, value=gap_text)
    cell.font = Font(italic=True, size=9.5, color="374151")
    cell.alignment = WRAP
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)
    ws.row_dimensions[row].height = 60

    for col_letter in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']:
        ws.column_dimensions[col_letter].width = 18
    ws.column_dimensions['A'].width = 20
    ws.column_dimensions['H'].width = 30


def create_sheet_sprint2(wb):
    """Sprint 2 - Enhanced Feedback Evidence."""
    ws = wb.create_sheet("Sprint 2 - Feedback Evidence")
    ws.sheet_properties.tabColor = "8B5CF6"

    row = 1
    row = add_title(ws, row, "Sprint 2 - Enhanced Feedback: Evidence for Design Decisions")
    row = add_note(ws, row, "Research and stakeholder evidence that drove the multi-stage feedback system (immediate -> hint -> worked example).")
    row += 1

    # Evidence ranking table
    row = add_subtitle(ws, row, "Enhancement Prioritisation (Evidence Tiers)")
    row += 1

    headers = ["Enhancement", "Evidence Tier", "Stakeholder Evidence", "Research Evidence", "Decision"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 5)
    row += 1

    enhancements = [
        ("Enhanced Feedback Quality", "Tier 1 (IMPLEMENTED)",
         "Mia: \"Would it tell me WHY I'm wrong?\"\nTraditional Teacher: \"How do you ensure questions test understanding?\"\nMarcus: \"Questions need to actually make me think\"",
         "65% of studies show auto-feedback improves performance BUT only with elaboration.\nBasic right/wrong feedback = no better than no feedback.\nStrategic hints + worked examples = significant improvement.",
         "IMPLEMENTED in Sprint 2: 3-stage feedback (immediate -> hint -> worked example)"),
        ("WCAG 2.2 AA Accessibility", "Tier 1 (DEFERRED)",
         "No stakeholder explicitly requested this",
         "UK schools must meet WCAG 2.2 AA. Government conducts compliance spot-checks since Oct 2024.",
         "DEFERRED: Algorithmically lightweight for A-level CS marks; accessibility is CSS/HTML not algorithmic"),
        ("Spaced Repetition System", "Tier 1 (DEFERRED)",
         "Mia: \"Can it space out when it asks me?\"\nAisha: \"I over-revise topics I already know\"",
         "One of most evidence-backed learning techniques. Anki/Quizlet success proves demand.",
         "DEFERRED: Requires fundamental architecture change; too complex for single sprint"),
        ("Progress Analytics Dashboard", "Tier 2",
         "Aisha: \"Can I see how I'm improving?\"\nMia: \"Show me even small progress\"",
         "\"Students with agency over progress tracking are more motivated\"",
         "PARTIALLY ADDRESSED in Sprint 1 progress page; full analytics deferred"),
        ("Skip-Ahead Mechanism", "Tier 2",
         "Marcus: \"If it makes me sit through stuff I already know, I'm closing it\"",
         "Adaptive learning increases retention for high achievers",
         "DEFERRED: Only one stakeholder strongly requested; weaker evidence base"),
        ("Teacher Features", "Tier 3",
         "Progressive Teacher: \"Could I see analytics?\"\nTraditional Teacher: \"Does this replace something?\"",
         "Teacher workflow integration determines adoption",
         "REJECTED: Scope expansion contradicts Analysis (student-directed tool)"),
        ("Gamification (badges/points)", "Tier 3",
         "Tyler: \"Make it feel like I'm getting somewhere\"",
         "Kahoot study: novelty decay after 2-3 weeks. Gamification can backfire.",
         "REJECTED: Evidence shows novelty decay; risk of trivialising learning"),
    ]

    for i, (enh, tier, stakeholder, research, decision) in enumerate(enhancements):
        for j, v in enumerate([enh, tier, stakeholder, research, decision], 1):
            ws.cell(row=row, column=j, value=v)

        # Color-code tier
        tier_cell = ws.cell(row=row, column=2)
        if "IMPLEMENTED" in tier:
            tier_cell.fill = GREEN_FILL
        elif "DEFERRED" in tier:
            tier_cell.fill = AMBER_FILL
        elif "Tier 3" in tier:
            tier_cell.fill = RED_FILL

        style_data_row(ws, row, 5, alt=(i % 2 == 0))
        ws.row_dimensions[row].height = 70
        row += 1

    row += 2

    # Feedback research summary
    row = add_subtitle(ws, row, "Feedback Quality Research Summary")
    row += 1

    headers2 = ["Feedback Type", "Description", "Effect on Learning", "Our Implementation"]
    for i, h in enumerate(headers2, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 4)
    row += 1

    feedback_types = [
        ("No feedback", "Student gets no indication of correctness", "Baseline - no improvement", "N/A"),
        ("Basic right/wrong", "\"Correct\" or \"Incorrect\" only", "No better than no feedback (research finding)", "Sprint 1 (SC3)"),
        ("Correct answer reveal", "Shows the right answer when wrong", "Minimal improvement; no understanding of WHY", "Sprint 1 (SC4 partial)"),
        ("Elaborated feedback", "Explains WHY wrong + hints + worked examples", "Significant improvement in learning outcomes", "Sprint 2 (multi-stage)"),
        ("Response-contingent", "Different feedback based on WHICH wrong answer", "Highest impact; addresses specific misconceptions", "Future enhancement"),
    ]

    for i, (ftype, desc, effect, impl) in enumerate(feedback_types):
        for j, v in enumerate([ftype, desc, effect, impl], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 4, alt=(i % 2 == 0))
        # Color the effect column
        effect_cell = ws.cell(row=row, column=3)
        if "Significant" in effect or "Highest" in effect:
            effect_cell.fill = GREEN_FILL
        elif "Minimal" in effect or "No better" in effect:
            effect_cell.fill = RED_FILL
        row += 1

    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['B'].width = 35
    ws.column_dimensions['C'].width = 45
    ws.column_dimensions['D'].width = 45
    ws.column_dimensions['E'].width = 40


def create_sheet_sprint3(wb):
    """Sprint 3 - UI/UX & Anti-Gaming Evidence."""
    ws = wb.create_sheet("Sprint 3 - UI & Anti-Gaming")
    ws.sheet_properties.tabColor = "EF4444"

    row = 1
    row = add_title(ws, row, "Sprint 3 - UI Polish, CRUD, Anti-Gaming: Evidence for Design Decisions")
    row = add_note(ws, row, "Research evidence that drove visual design, anti-gaming measures, and onboarding decisions.")
    row += 1

    # Color psychology evidence
    row = add_subtitle(ws, row, "Color Psychology Evidence for Blue Trust Palette")
    row += 1

    headers = ["Finding", "Source", "Application in Sprint 3"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 3)
    row += 1

    color_data = [
        ("\"Blue evokes security and reliability\" - most common choice for trust", "Color psychology research (Shift eLearning)", "Primary color changed to blue (#2563EB)"),
        ("\"Users form judgments about credibility in under 90 seconds - 90% based on color\"", "Psychological studies on UI perception", "Replaced default grey with professional blue palette"),
        ("\"Calming colors ideal for educational apps designed to promote focus and learning\"", "Educational app design research", "Used blue/green/amber instead of aggressive reds"),
        ("\"For higher learning, [blue] can be especially useful\"", "Education web design research (Progress)", "Applied across headers, buttons, links, cards"),
        ("Jordan: \"There's a million apps that say they help you revise. They all feel like school.\"", "Stakeholder interview", "Design must feel professional, not institutional"),
    ]

    for i, (finding, source, app) in enumerate(color_data):
        for j, v in enumerate([finding, source, app], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 3, alt=(i % 2 == 0))
        row += 1

    row += 2

    # Anti-gaming measures
    row = add_subtitle(ws, row, "Anti-Gaming Measures: Evidence and Implementation")
    row += 1

    headers2 = ["Measure", "Stakeholder/Research Evidence", "Implementation", "Complexity Level"]
    for i, h in enumerate(headers2, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 4)
    row += 1

    anti_gaming = [
        ("Fisher-Yates answer shuffle",
         "Traditional Teacher: \"Will students just guess answers to get through quickly?\"\nResearch: Randomizing options deters pattern guessing.",
         "Python random.shuffle() on MCQ options before rendering; maps shuffled index back to correct answer",
         "A-level appropriate (list manipulation algorithm)"),
        ("correct_answer removed from API",
         "Edpuzzle has publicly available answer-extraction browser extensions.\nResearch: \"Client-side answers are trivially extracted.\"",
         "Server-side validation only; /api/checkpoints returns questions WITHOUT correct_answer field",
         "A-level appropriate (server-side security)"),
        ("2-second submit delay",
         "Tyler: \"I'm really good at giving answers that sound right but are empty.\"\nResearch: Rapid-fire submission indicates gaming.",
         "JavaScript disabled submit button for 2 seconds; \"Wait...\" text displayed",
         "A-level appropriate (DOM manipulation + timing)"),
        ("Prevent video skip-ahead",
         "Edpuzzle's Prevent Skipping feature is their core anti-bypass.\nTeacher: \"Students figured out how to click through without reading.\"",
         "Track furthest_allowed_timestamp; disable seek forward; only advance after answering",
         "A-level appropriate (state management)"),
    ]

    for i, (measure, evidence, impl, complexity) in enumerate(anti_gaming):
        for j, v in enumerate([measure, evidence, impl, complexity], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 4, alt=(i % 2 == 0))
        ws.row_dimensions[row].height = 60
        row += 1

    row += 2

    # Onboarding evidence
    row = add_subtitle(ws, row, "Onboarding & Empty States: Evidence")
    row += 1

    headers3 = ["Pattern", "Research Finding", "Application"]
    for i, h in enumerate(headers3, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 3)
    row += 1

    onboarding = [
        ("Empty state design", "\"Early-stage abandonment often occurs when users are met with empty screen and no clear direction\" (NN/G)", "Added onboarding modal for first-time users with step-by-step guide"),
        ("Starter content", "\"Starter content allows new users to get started quickly\" (NN/G)", "Contextual tooltips on hover over key UI elements"),
        ("Supportive progress framing", "\"Progress tracking celebrations prevent data from feeling punitive\" (Educational Voice)", "Badges: 'First Steps', 'Improving', 'Mastering' based on score trajectory"),
        ("Growth language", "\"Attach positive emotions to progress tracking\" (Educational Voice)", "Score-dependent encouraging messages in session summary"),
    ]

    for i, (pattern, finding, app) in enumerate(onboarding):
        for j, v in enumerate([pattern, finding, app], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 3, alt=(i % 2 == 0))
        row += 1

    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 50
    ws.column_dimensions['C'].width = 50
    ws.column_dimensions['D'].width = 35


def create_sheet_success_criteria(wb):
    """Success Criteria traceability matrix."""
    ws = wb.create_sheet("Success Criteria Trace")
    ws.sheet_properties.tabColor = "059669"

    row = 1
    row = add_title(ws, row, "Success Criteria: Evidence Traceability Matrix", merge_cols=5)
    row = add_note(ws, row, "Maps each success criterion to the stakeholder/research evidence that justified it.", merge_cols=5)
    row += 1

    headers = ["SC#", "Criterion", "Evidence Source", "Stakeholder Quote", "Sprint Implemented"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 5)
    row += 1

    criteria = [
        ("SC1", "Pause video at checkpoints with question",
         "7/9 stakeholders independently described this",
         "Tyler: \"What if it just... stopped?\"",
         "Sprint 1"),
        ("SC2", "Questions test application, not just recall",
         "All 9 stakeholders defined understanding as 'applying to new context'",
         "Mia: \"Not just definitions... it's the application stuff I struggle with.\"",
         "Sprint 1"),
        ("SC3", "Immediate feedback after each answer",
         "Real-time feedback gap identified by 4 stakeholders",
         "Mia: \"I wish there was something that told me during revision, not after.\"",
         "Sprint 1"),
        ("SC4", "Constructive wrong-answer feedback",
         "Research: basic right/wrong = no improvement; elaborated feedback required",
         "Mia: \"If I get something wrong, explain why.\"",
         "Sprint 1 (basic) -> Sprint 2 (multi-stage)"),
        ("SC5", "Students choose their own videos",
         "Edpuzzle gap: teacher-dependent model excludes independent revision",
         "Jordan: \"Apps that feel like school - nobody uses them.\"",
         "Sprint 1"),
        ("SC6", "Works with YouTube videos",
         "YouTube is primary revision platform; 80% of Tyler's revision",
         "Tyler: \"YouTube is like 80% of my revision.\"",
         "Sprint 1"),
        ("SC7", "Session performance summary",
         "Progress visibility requested by 5 stakeholders",
         "Tyler: \"Make it feel like I'm actually getting somewhere.\"",
         "Sprint 1"),
        ("SC8", "Historical progress tracking",
         "Aisha/Mia need evidence their effort is working",
         "Aisha: \"Can I see how I'm improving?\"",
         "Sprint 1"),
        ("SC9", "Completion indicator",
         "General UX best practice for session closure",
         "N/A (standard UX requirement)",
         "Sprint 1"),
        ("SC10", "Question creation at timestamps",
         "Analysis 1.4: student question creation = elaboration technique",
         "Research: creating questions forces deeper engagement",
         "Sprint 1"),
        ("SC11", "Questions load within 3 seconds",
         "UX research: delays > 3s cause perceived system failure",
         "Marcus: \"Don't waste my time.\"",
         "Sprint 1"),
        ("SC12", "Works in Chrome and Firefox",
         "Standard cross-browser requirement",
         "N/A (standard requirement)",
         "Sprint 1"),
        ("SC13", "Navigable without instructions",
         "UX research: reducing friction keeps students focused on learning",
         "Tyler: \"Zero activation energy\" requirement",
         "Sprint 1 -> Sprint 3 (onboarding added)"),
    ]

    for i, (sc, criterion, evidence, quote, sprint) in enumerate(criteria):
        for j, v in enumerate([sc, criterion, evidence, quote, sprint], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 5, alt=(i % 2 == 0))
        row += 1

    ws.column_dimensions['A'].width = 8
    ws.column_dimensions['B'].width = 40
    ws.column_dimensions['C'].width = 40
    ws.column_dimensions['D'].width = 45
    ws.column_dimensions['E'].width = 25


def create_sheet_decisions(wb):
    """Key design decisions and their evidence."""
    ws = wb.create_sheet("Design Decisions")
    ws.sheet_properties.tabColor = "EC4899"

    row = 1
    row = add_title(ws, row, "Key Design Decisions: Evidence Trail")
    row = add_note(ws, row, "Major design choices made during the project and the evidence that justified each one.")
    row += 1

    headers = ["Decision", "Alternatives Considered", "Evidence For", "Evidence Against", "Final Choice"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 5)
    row += 1

    decisions = [
        ("Student-created questions\n(not AI-generated)",
         "AI auto-generation from video transcripts",
         "Analysis 1.4: question creation is elaboration technique.\nAI-generated questions often test recall only.\nA-level CS requires student-written algorithms.",
         "Higher friction; requires student effort upfront.\nMarcus: might not bother creating questions.",
         "STUDENT-CREATED: Aligns with stakeholder-backed elaboration. AI would remove core learning activity."),
        ("Short answer + MCQ\n(not open-ended only)",
         "Open-ended only; MCQ only; Mix",
         "MCQ can be auto-graded instantly (SC3).\nShort answer tests recall + application.\nEdpuzzle's open-ended questions require teacher grading.",
         "MCQ can be guessed (addressed by shuffle).\nShort answer matching is imperfect.",
         "BOTH: MCQ for quick recall + short answer for application. Auto-graded for real-time feedback."),
        ("Multi-stage feedback\n(hint -> worked example)",
         "Single feedback message; Immediate correct answer reveal",
         "Research: elaborated feedback >> basic right/wrong.\nMia: \"Tell me WHY I'm wrong.\"\n65% of studies show improvement with elaboration.",
         "Adds complexity to question creation form.\nMore fields = more friction for question creator.",
         "MULTI-STAGE: Research evidence overwhelming. Added hint + worked_example fields to DB."),
        ("Blue trust palette\n(not default grey)",
         "Green (growth); Purple (creativity); Default grey",
         "Color psychology: blue = trust/reliability.\n90% of first impressions based on color.\nJordan: tool must not feel like 'school software'.",
         "Purely aesthetic; no algorithmic complexity.\nMight seem over-designed for A-level project.",
         "BLUE: Professional appearance shifts perception. Low implementation effort, high UX impact."),
        ("Fisher-Yates shuffle\n(not pre-computed)",
         "Store shuffled order in DB; No randomization; Frontend shuffle",
         "Teacher: \"Students will game it.\"\nResearch: randomization deters pattern guessing.\nFisher-Yates is O(n) - good algorithmic demo.",
         "Adds backend complexity.\nNeed to map shuffled index back to correct answer.",
         "FISHER-YATES: Demonstrates A-level algorithm. Server-side prevents client manipulation."),
        ("Flask + SQLite\n(not Django/React)",
         "Django; React + API; Electron desktop app",
         "A-level appropriate complexity.\nFlask is lightweight; student can explain every line.\nSQLite requires no server setup.",
         "No user authentication built-in.\nSQLite not suitable for concurrent users.",
         "FLASK + SQLITE: Simplest stack that demonstrates required concepts. Can explain fully in NEA."),
    ]

    for i, (decision, alts, evidence_for, evidence_against, final) in enumerate(decisions):
        for j, v in enumerate([decision, alts, evidence_for, evidence_against, final], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 5, alt=(i % 2 == 0))
        ws.row_dimensions[row].height = 90
        row += 1

    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['C'].width = 40
    ws.column_dimensions['D'].width = 35
    ws.column_dimensions['E'].width = 40


def create_sheet_bibliography(wb):
    """Bibliography sheet with all sources ordered by section."""
    ws = wb.create_sheet("Bibliography")
    ws.sheet_properties.tabColor = "6B7280"

    row = 1
    row = add_title(ws, row, "Bibliography: Sources Ordered by NEA Section", merge_cols=4)
    row = add_note(ws, row, "All online resources and research cited in the NEA, ordered by the section they informed.", merge_cols=4)
    row += 1

    headers = ["Source Title", "URL", "NEA Section", "How It Was Used"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=row, column=i, value=h)
    style_header_row(ws, row, 4)
    row += 1

    sources = [
        # 1.1
        ("Freesciencelessons YouTube Channel", "https://www.youtube.com/@Freesciencelessons", "1.1 Problem Identification", "Evidenced scale of video-based revision (900K+ subs, 203M views)"),
        ("Ofcom: Online Nation Report 2024", "https://www.ofcom.org.uk/research-and-data/online-research/online-nation", "1.1 Problem Identification", "UK video consumption stats; YouTube as 2nd most-watched platform"),
        ("Active Learning vs Passive Learning (HMH)", "https://www.hmhco.com/blog/active-learning-vs-passive-learning", "1.1 Problem Identification", "Retention gap data: 93% active vs 79% passive; 54% test score difference"),
        ("Optimal Video Length for Student Engagement (edX)", "https://blog.edx.org/optimal-video-length-student-engagement", "1.1 Problem Identification", "Engagement drop-off: full at <6 min, ~50% at 9-12 min"),
        ("Smartphone Distraction and Academic Performance (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6214874/", "1.1 Problem Identification", "42% of teenagers report smartphones affect grades"),

        # 1.2
        ("Measuring Actual vs Feeling of Learning (PNAS)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6765278/", "1.2 Stakeholder Research", "Informed interview design around familiarity-understanding gap"),
        ("The Student Room", "https://www.thestudentroom.co.uk/", "1.2 Stakeholder Research", "Student language patterns about video revision ('quick revision', 'relearn')"),

        # 1.3
        ("Edpuzzle: Hold Students Accountable", "https://support.edpuzzle.com/hc/en-us/articles/360007745911", "1.3 Existing Solutions", "Researched Edpuzzle's forced engagement features"),
        ("Edpuzzle: Prevent Skipping Feature", "https://support.edpuzzle.com/hc/en-us/articles/360010173931", "1.3 Existing Solutions", "Analysed anti-bypass mechanisms in closest competitor"),
        ("Edpuzzle: Immediate Feedback", "https://support.edpuzzle.com/hc/en-us/articles/360007545352", "1.3 Existing Solutions", "Compared feedback mechanisms to proposed design"),
        ("Khan Academy Video Player Features", "https://support.khanacademy.org/hc/en-us/articles/204794840", "1.3 Existing Solutions", "Identified video-exercise separation as key gap"),
        ("Seneca Learning", "https://senecalearning.com/", "1.3 Existing Solutions", "Evaluated UK revision platform - text-based, not video"),
        ("Quizlet", "https://quizlet.com/", "1.3 Existing Solutions", "Assessed flashcard recall testing limitations"),
        ("Anki", "https://apps.ankiweb.net/", "1.3 Existing Solutions", "Evaluated spaced repetition algorithm and usability barriers"),
        ("Forest App", "https://www.forestapp.cc/", "1.3 Existing Solutions", "Assessed focus tools vs learning verification tools"),

        # Sprint 2
        ("Automatic Feedback in Online Learning (ScienceDirect)", "https://www.sciencedirect.com/science/article/pii/S2666920X21000217", "Sprint 2 - Enhanced Feedback", "65% of studies show feedback improves performance, but only with elaboration"),
        ("Right/Wrong Feedback: Consequences for Learning (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4073309/", "Sprint 2 - Enhanced Feedback", "Basic right/wrong = no better than no feedback; drove multi-stage design"),
        ("Repairing Errors With Elaborative Feedback (Wiley)", "https://onlinelibrary.wiley.com/doi/10.1002/jcal.70199", "Sprint 2 - Enhanced Feedback", "Strategic hints and worked examples as scaffolding"),
        ("WCAG 2.2 AA Overview (DfE)", "https://accessibility.education.gov.uk/guidelines/wcag", "Sprint 2 Research (deferred)", "UK schools must meet WCAG 2.2 AA for digital services"),
        ("Student Engagement Platforms 2026", "https://www.startupwars.com/guides/top-student-engagement-platform/", "Sprint 2 Research", "Progress tracking and student agency research"),
        ("UX Design for Education (Backpack Interactive)", "https://backpackinteractive.com/insights/ux-design-for-education/", "Sprint 2 Research", "UI must reduce cognitive friction for learning"),

        # Sprint 3
        ("Color Psychology in Educational Apps (Shift eLearning)", "https://www.shiftelearning.com/blog/bid/348188/6-ways-color-psychology-can-be-used-to-design-effective-elearning", "Sprint 3 - UI Polish", "Blue = trust/reliability; informed palette decision"),
        ("Education Web Design: Color Psychology (Progress)", "https://www.progress.com/blogs/using-color-psychology-education-web-design", "Sprint 3 - UI Polish", "Cool tones for credibility in educational platforms"),
        ("Empty State Interface Design (NN/G)", "https://www.nngroup.com/articles/empty-state-interface-design/", "Sprint 3 - Onboarding", "Guided onboarding modal and empty state patterns"),
        ("Mobbin: Empty States", "https://mobbin.com/glossary/empty-state", "Sprint 3 - Onboarding", "Empty state design pattern reference"),
        ("Student Progress Tracking (Educational Voice)", "https://educationalvoice.co.uk/student-progress-tracking/", "Sprint 3 - Progress Framing", "Supportive vs punitive progress framing"),
        ("Kahoot Gamification Study (Frontiers)", "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1370084/full", "Sprint 3 Research", "Novelty decay evidence; informed decision against complex gamification"),
        ("Anti-Cheating in Online Exams (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8898996/", "Sprint 3 - Anti-Gaming", "Multi-layered anti-bypass: randomization + server-side validation"),
        ("Question Randomization Guide (FlexiQuiz)", "https://www.flexiquiz.com/Help/configure/question-randomization", "Sprint 3 - Anti-Gaming", "Answer shuffling and question order randomization patterns"),
        ("Student Motivation in Online Platforms", "https://blogs.city.ac.uk/learningatcity/2021/11/24/motivation-and-the-design-of-online-learning-platforms/", "Sprint 3 - Onboarding", "First-time user experience and abandonment prevention"),
        ("Nearpod: Interactive Lessons", "https://nearpod.com/blog/tips-tricks-to-create-your-own-nearpod-lesson/", "Sprint 3 Research", "Lesson builder UX: leverage existing mental models"),
    ]

    for i, (title, url, section, usage) in enumerate(sources):
        for j, v in enumerate([title, url, section, usage], 1):
            ws.cell(row=row, column=j, value=v)
        style_data_row(ws, row, 4, alt=(i % 2 == 0))

        # Make URL blue
        url_cell = ws.cell(row=row, column=2)
        url_cell.font = Font(size=9, color="2563EB", underline="single")

        row += 1

    ws.column_dimensions['A'].width = 40
    ws.column_dimensions['B'].width = 55
    ws.column_dimensions['C'].width = 25
    ws.column_dimensions['D'].width = 50


def main():
    print("Creating Evidence & Findings Spreadsheet...")

    wb = Workbook()

    print("  Sheet 1: Problem Identification evidence...")
    create_sheet_1_1(wb)

    print("  Sheet 2: Stakeholder Research findings...")
    create_sheet_1_2(wb)

    print("  Sheet 3: Existing Solutions gap analysis...")
    create_sheet_1_3(wb)

    print("  Sheet 4: Sprint 2 feedback evidence...")
    create_sheet_sprint2(wb)

    print("  Sheet 5: Sprint 3 UI & anti-gaming evidence...")
    create_sheet_sprint3(wb)

    print("  Sheet 6: Success Criteria traceability...")
    create_sheet_success_criteria(wb)

    print("  Sheet 7: Design Decisions evidence trail...")
    create_sheet_decisions(wb)

    print("  Sheet 8: Bibliography...")
    create_sheet_bibliography(wb)

    wb.save(OUTPUT_PATH)
    print(f"\nSaved to: {OUTPUT_PATH}")
    print(f"Total sheets: {len(wb.sheetnames)}")
    print(f"Sheets: {', '.join(wb.sheetnames)}")


if __name__ == '__main__':
    main()
