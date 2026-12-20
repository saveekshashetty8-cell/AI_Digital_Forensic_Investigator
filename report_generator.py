import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def generate_pdf_report(scan: dict, user_name: str, output_path: str):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc = SimpleDocTemplate(output_path, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Heading1"],
        fontSize=18,
        textColor=colors.HexColor("#1e293b"),
        spaceAfter=6,
    )
    sub_style = ParagraphStyle(
        "SubStyle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#475569"),
        spaceAfter=14,
    )
    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        fontSize=12,
        textColor=colors.HexColor("#0f172a"),
        spaceBefore=12,
        spaceAfter=6,
    )
    body_style = ParagraphStyle(
        "BodyStyle",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#1e293b"),
    )

    risk_color = colors.HexColor("#16a34a")
    if scan["risk_level"] == "Critical Risk":
        risk_color = colors.HexColor("#b91c1c")
    elif scan["risk_level"] == "High Risk":
        risk_color = colors.HexColor("#dc2626")
    elif scan["risk_level"] == "Medium Risk":
        risk_color = colors.HexColor("#d97706")

    story = []
    story.append(Paragraph("AI Digital Forensic Investigator", title_style))
    story.append(Paragraph("Digital Scam & Threat Analysis Safety Report", sub_style))

    meta_data = [
        ["Report ID", f"DFI-{scan['id']:05d}", "Generated On", datetime.now().strftime("%Y-%m-%d %H:%M")],
        ["User", user_name, "Input Type", scan["input_type"].upper()],
        ["Risk Level", scan["risk_level"], "Risk Score", f"{scan['risk_score']} / 100"],
        ["Guardian Shared", "Yes (User Permitted)" if scan["shared_with_guardian"] else "No", "Share Token", scan["share_token"]],
    ]
    meta_table = Table(meta_data, colWidths=[95, 160, 95, 160])
    meta_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#f1f5f9")),
        ("BACKGROUND", (2, 0), (2, -1), colors.HexColor("#f1f5f9")),
        ("TEXTCOLOR", (1, 2), (1, 2), risk_color),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 2), (1, 2), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ("PADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("Analyzed Content / Message", section_style))
    safe_content = (scan["original_content"] or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    story.append(Paragraph(safe_content, body_style))

    story.append(Paragraph("Detected Red Flags & Forensic Signals", section_style))
    details = scan.get("signal_details_list", [])
    if details:
        for d in details:
            story.append(Paragraph(f"• {d}", body_style))
    else:
        story.append(Paragraph("• No high-risk red flags detected.", body_style))

    story.append(Paragraph("Explanation & Safety Assessment (English)", section_style))
    story.append(Paragraph(scan["explanation_en"], body_style))

    story.append(Paragraph("Recommended Precautions", section_style))
    precautions = [
        "Never share OTPs, UPI PINs, CVVs, or passwords over SMS, WhatsApp, or phone calls.",
        "Do not click shortened or unfamiliar links claiming urgent account suspension or KYC updates.",
        "Verify messages directly using your bank's official mobile app or printed helpline number.",
        "Report suspected cyber fraud immediately by dialing 1930 or visiting https://cybercrime.gov.in.",
    ]
    for p in precautions:
        story.append(Paragraph(f"• {p}", body_style))

    story.append(Spacer(1, 20))
    story.append(Paragraph("Note: For regional scripts (Kannada, Tamil, Telugu), view the interactive web report or use Listen (Read Aloud).", sub_style))

    doc.build(story)
    return output_path
