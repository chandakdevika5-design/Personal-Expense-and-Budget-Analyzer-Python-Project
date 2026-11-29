from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pptx import Presentation
from pptx.util import Inches as PptInches, Pt as PptPt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
CHART = BASE_DIR / "charts" / "spending_vs_budget_2026-09.png"
REPORT_TEXT = BASE_DIR / "reports" / "monthly_report_2026-09.txt"


def add_report_heading(document, text, level=1):
    heading = document.add_heading(text, level=level)
    heading.alignment = WD_ALIGN_PARAGRAPH.LEFT


def create_docx_report():
    document = Document()
    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("PERSONAL EXPENSE AND BUDGET ANALYZER")
    run.bold = True
    run.font.size = Pt(18)

    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.add_run(
        "Project Report\nComputational Thinking and Programming (2026CSAE100)"
    )

    add_report_heading(document, "1. Project Title and Team Details")
    document.add_paragraph(
        "Team: Badal Prakash Saini (S26CSEU2725), "
        "Devika Chandak (S26CSEU2714), and Nimish Rawat (S26CSEU2730)\n"
        "Batch/Section: 76/38 | Academic Year: 2026-27"
    )

    add_report_heading(document, "2. Problem Statement")
    document.add_paragraph(
        "Students and first-time earners often spend from a limited monthly "
        "amount without clear records. The application stores income and expenses "
        "as CSV data and converts it into monthly summaries, category rankings, "
        "budget alerts, comparisons, reports, and charts."
    )

    add_report_heading(document, "3. Objectives")
    objectives = [
        "Validate and store income and expense transactions.",
        "Calculate monthly income, expenses, savings, savings rate, and average daily spending.",
        "Rank expense categories and identify the highest-spending category.",
        "Compare spending against budgets using clear rule-based alerts.",
        "Compare months and generate text reports and bar charts."
    ]
    for objective in objectives:
        document.add_paragraph(objective, style="List Number")

    add_report_heading(document, "4. Main Features / Modules")
    features = [
        ("Transaction Entry", "Adds validated income or expense records."),
        ("View Transactions", "Displays a selected month's transactions in date order."),
        ("Monthly Summary", "Calculates totals, savings, savings rate, and daily average."),
        ("Category Analysis", "Ranks expense categories and calculates percentage share."),
        ("Budget Alerts", "Displays SAFE, CAUTION, WARNING, or EXCEEDED."),
        ("Set Budget", "Creates or updates category monthly limits."),
        ("Month Comparison", "Shows expense change in rupees, percentage, and trend."),
        ("Report and Chart", "Creates a text report and spending-versus-budget chart.")
    ]
    for name, description in features:
        paragraph = document.add_paragraph(style="List Bullet")
        paragraph.add_run(name + ": ").bold = True
        paragraph.add_run(description)

    add_report_heading(document, "5. Algorithm and Program Design")
    document.add_paragraph(
        "The main menu repeatedly accepts a choice and calls a dedicated function "
        "for the selected feature. The program loads valid rows from expenses.csv "
        "and budgets.csv, filters the chosen month, performs calculations, and "
        "displays or saves the result."
    )

    add_report_heading(document, "6. Python Concepts Used")
    document.add_paragraph(
        "Functions, dictionaries, lists, loops, conditional statements, string "
        "handling, exceptions, the csv and datetime modules, file operations, "
        "input validation, and Matplotlib visualization."
    )

    add_report_heading(document, "7. Computational Feature")
    document.add_paragraph(
        "The budget engine calculates percent used as spent divided by the monthly "
        "budget limit, multiplied by 100. Results up to 70% are SAFE, above 70% "
        "through 90% are CAUTION, above 90% through 100% are WARNING, and above "
        "100% are EXCEEDED."
    )

    add_report_heading(document, "8. Important Screenshots / Outputs")
    if CHART.exists():
        document.add_paragraph("Generated September 2026 spending-versus-budget chart:")
        document.add_picture(str(CHART), width=Inches(6.2))

    if REPORT_TEXT.exists():
        document.add_paragraph("Generated text report:")
        document.add_paragraph(REPORT_TEXT.read_text(encoding="utf-8"))

    add_report_heading(document, "9. Testing")
    document.add_paragraph(
        "Testing uses unittest to verify monthly totals and savings, category "
        "ranking, and all four budget alert boundaries. Command: "
        "py -m unittest test_expense_analyzer.py -v"
    )

    add_report_heading(document, "10. Team-Member Contributions")
    contributions = [
        "Badal Prakash Saini: input validation, CSV load/save, transaction entry, view transactions, and set budget.",
        "Devika Chandak: monthly summary, category analysis, budget alert engine, and analysis functions.",
        "Nimish Rawat: month comparison, report generation, chart generation, testing, and integration."
    ]
    for contribution in contributions:
        document.add_paragraph(contribution, style="List Bullet")

    add_report_heading(document, "11. Conclusion and Future Improvements")
    document.add_paragraph(
        "The project provides a complete, understandable workflow for personal "
        "budget management. Future improvements could include recurring "
        "transactions, an optional graphical interface, export to Excel, and "
        "long-term trend analysis."
    )

    document.save(BASE_DIR / "Project_Report.docx")


def create_pdf_report():
    styles = getSampleStyleSheet()
    styles["Title"].alignment = TA_CENTER
    document = SimpleDocTemplate(
        str(BASE_DIR / "Project_Report.pdf"),
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    content = [
        Paragraph("PERSONAL EXPENSE AND BUDGET ANALYZER", styles["Title"]),
        Paragraph("Project Report", styles["Heading2"]),
        Spacer(1, 12),
        Paragraph("Team Details", styles["Heading2"]),
        Paragraph(
            "Badal Prakash Saini - S26CSEU2725<br/>"
            "Devika Chandak - S26CSEU2714<br/>"
            "Nimish Rawat - S26CSEU2730<br/>"
            "Batch/Section: 76/38",
            styles["BodyText"]
        ),
        Paragraph("Problem Statement", styles["Heading2"]),
        Paragraph(
            "The system stores income and expenses, calculates useful monthly "
            "summaries, compares spending with budgets, and produces reports "
            "and charts.",
            styles["BodyText"]
        ),
        Paragraph("Objectives", styles["Heading2"]),
        Paragraph(
            "1. Record and validate transactions.<br/>"
            "2. Calculate savings and spending summaries.<br/>"
            "3. Rank categories and identify the highest spender.<br/>"
            "4. Apply budget alert rules.<br/>"
            "5. Compare months and generate reports and charts.",
            styles["BodyText"]
        ),
        Paragraph("Main Features", styles["Heading2"]),
        Paragraph(
            "Transaction entry, transaction viewing, monthly summary, category "
            "analysis, budget alerts, budget setting, month comparison, text "
            "report generation, and chart generation.",
            styles["BodyText"]
        ),
        Paragraph("Python Concepts Used", styles["Heading2"]),
        Paragraph(
            "Functions, dictionaries, lists, loops, conditions, csv, datetime, "
            "exception handling, file operations, input validation, and Matplotlib.",
            styles["BodyText"]
        ),
        Paragraph("Testing", styles["Heading2"]),
        Paragraph(
            "Focused unittest cases cover monthly summary, category ranking, "
            "and SAFE/CAUTION/WARNING/EXCEEDED boundary behavior.",
            styles["BodyText"]
        ),
        Paragraph("Team Contributions", styles["Heading2"]),
        Paragraph(
            "Badal: input validation and file handling.<br/>"
            "Devika: monthly/category analysis and alerts.<br/>"
            "Nimish: comparison, report, chart, and testing.",
            styles["BodyText"]
        ),
        PageBreak()
    ]
    if CHART.exists():
        content.extend([
            Paragraph("Important Output Screenshot", styles["Heading2"]),
            Image(str(CHART), width=470, height=282),
            Spacer(1, 12),
        ])
    if REPORT_TEXT.exists():
        content.extend([
            Paragraph("Generated Monthly Report", styles["Heading2"]),
            Paragraph(REPORT_TEXT.read_text(encoding="utf-8").replace("\n", "<br/>"),
                      styles["BodyText"])
        ])
    document.build(content)


def create_presentation():
    presentation = Presentation()
    presentation.slide_width = PptInches(13.333)
    presentation.slide_height = PptInches(7.5)

    slides = [
        ("Personal Expense and Budget Analyzer",
         "Team: Badal Prakash Saini, Devika Chandak, Nimish Rawat"),
        ("Problem and Intended Users",
         "Problem: spending is often tracked informally.\n"
         "Users: college students, hostel residents, first-time earners, and young professionals."),
        ("Objectives",
         "1. Store transactions safely\n"
         "2. Analyse monthly spending\n"
         "3. Rank categories\n"
         "4. Alert when budgets are at risk\n"
         "5. Compare months and generate reports"),
        ("Main Features",
         "Transaction entry and viewing\nSet category budgets\nMonthly summary and category ranking\n"
         "Budget alerts\nMonth comparison\nText report and bar chart"),
        ("Program Design",
         "CSV files: expenses.csv and budgets.csv\n"
         "Separate functions for input, file handling, calculations, and output\n"
         "Main menu controls all modules"),
        ("Computational Feature",
         "Percent used = (spent / budget limit) x 100\n"
         "SAFE: <=70% | CAUTION: <=90%\n"
         "WARNING: <=100% | EXCEEDED: >100%"),
        ("Testing and Outputs",
         "3 unittest cases passed\n"
         "Monthly summary and category ranking verified\n"
         "Alert boundary behavior verified"),
        ("Team Contributions and Conclusion",
         "Badal: validation and CSV handling\n"
         "Devika: analysis and alerts\n"
         "Nimish: comparison, report, chart, testing\n"
         "Conclusion: a complete, understandable personal finance tool"),
    ]

    for index, (heading, body) in enumerate(slides):
        slide = presentation.slides.add_slide(presentation.slide_layouts[1])
        slide.shapes.title.text = heading
        slide.placeholders[1].text = body
        slide.shapes.title.text_frame.paragraphs[0].font.size = PptPt(28)
        slide.placeholders[1].text_frame.paragraphs[0].font.size = PptPt(20)

    presentation.save(BASE_DIR / "Presentation.pptx")


if __name__ == "__main__":
    create_docx_report()
    create_pdf_report()
    create_presentation()
    print("Created Project_Report.docx")
    print("Created Project_Report.pdf")
    print("Created Presentation.pptx")
