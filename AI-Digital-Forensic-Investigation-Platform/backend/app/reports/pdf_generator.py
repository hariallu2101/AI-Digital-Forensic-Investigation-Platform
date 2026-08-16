from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER

def create_case_report(case, output):
    styles = getSampleStyleSheet()
    title = styles["Title"]
    title.alignment = TA_CENTER
    story = [
        Paragraph("AI-Powered Digital Forensic Investigation Report", title),
        Spacer(1, 12),
        Paragraph(f"<b>Case:</b> {case.case_name}", styles["Normal"]),
        Paragraph(f"<b>Investigator:</b> {case.investigator}", styles["Normal"]),
        Paragraph(f"<b>Created:</b> {case.created_at.isoformat()}", styles["Normal"]),
        Spacer(1, 12),
        Paragraph("<b>Description</b>", styles["Heading2"]),
        Paragraph(case.description or "No description supplied.", styles["Normal"]),
        Spacer(1, 12),
    ]

    story.append(Paragraph("Evidence", styles["Heading2"]))
    evidence_data = [["File", "Type", "Size", "SHA-256"]]
    for e in case.evidence:
        evidence_data.append([e.filename, e.evidence_type, str(e.size), e.sha256])
    if len(evidence_data) == 1:
        evidence_data.append(["None", "-", "-", "-"])
    table = Table(evidence_data, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
        ("FONTSIZE", (0,0), (-1,-1), 7),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story += [table, Spacer(1, 14)]

    story.append(Paragraph("Findings", styles["Heading2"]))
    for f in case.findings:
        story += [
            Paragraph(f"<b>{f.severity} — {f.title} ({f.score}/100)</b>", styles["Normal"]),
            Paragraph(f"<b>Source:</b> {f.source}", styles["Normal"]),
            Paragraph(f.details or "No additional details.", styles["Normal"]),
            Spacer(1, 8)
        ]
    if not case.findings:
        story.append(Paragraph("No findings recorded.", styles["Normal"]))

    story.append(PageBreak())
    story.append(Paragraph("Investigation Timeline", styles["Heading2"]))
    timeline = [["Time", "Source", "Description"]]
    for event in case.timeline:
        timeline.append([event.event_time, event.source, event.description])
    if len(timeline) == 1:
        timeline.append(["-", "-", "No timeline events recorded."])
    t2 = Table(timeline, repeatRows=1, colWidths=[110, 100, 310])
    t2.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
        ("FONTSIZE", (0,0), (-1,-1), 7),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.append(t2)

    story += [
        Spacer(1, 20),
        Paragraph(
            "<b>Method note:</b> This report contains automated analysis intended to assist an investigator. "
            "AI/risk scores are not proof of malicious activity and should be independently validated.",
            styles["Italic"]
        )
    ]
    doc = SimpleDocTemplate(str(output), pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    doc.build(story)
