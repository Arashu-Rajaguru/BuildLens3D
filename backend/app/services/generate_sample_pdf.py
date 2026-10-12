import os
import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

UPLOAD_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "uploads"
)
os.makedirs(UPLOAD_DIR, exist_ok=True)

SAMPLE_PDF_PATH = os.path.join(UPLOAD_DIR, "Central_Terminal_Metro_Construction_Plan_Schedule.pdf")

def generate_sample_construction_plan_pdf(output_path: str = SAMPLE_PDF_PATH) -> str:
    """Generates a professional sample construction schedule & plan PDF."""
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0f172a')
    )
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#0284c7')
    )
    section_title = ParagraphStyle(
        'SectionTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#1e293b')
    )
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#334155')
    )
    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white
    )
    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor('#0f172a')
    )

    story = []

    # Title & Metadata
    story.append(Paragraph("BUILDLENS 4D — OFFICIAL CONSTRUCTION PLAN & SCHEDULE SPECIFICATION", subtitle_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Central Terminal Metro Station Box — Phase 4D", title_style))
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#0284c7'), spaceAfter=12))

    # Project Info Box
    info_data = [
        [
            Paragraph("<b>Project ID:</b> proj-terminal-04", body_style),
            Paragraph("<b>Contractor:</b> Apex Infra Consortium", body_style),
            Paragraph("<b>Execution Baseline:</b> October 12, 2026", body_style)
        ],
        [
            Paragraph("<b>Timeline Start:</b> August 15, 2026", body_style),
            Paragraph("<b>Completion Date:</b> November 30, 2026", body_style),
            Paragraph("<b>Total Duration:</b> 107 Calendar Days", body_style)
        ],
        [
            Paragraph("<b>Spatial Zone:</b> Central Transit Hub, Zone 3", body_style),
            Paragraph("<b>BIM Specification:</b> IFC 4D Architectural Model", body_style),
            Paragraph("<b>Governing Standard:</b> ISO 19650-2", body_style)
        ]
    ]
    info_table = Table(info_data, colWidths=[2.3 * inch, 2.3 * inch, 2.3 * inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8fafc')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 14))

    # Section 1: Executive 4D Schedule Timeline Milestones
    story.append(Paragraph("1. Executive 4D Construction Milestone Schedule", section_title))
    story.append(Spacer(1, 6))

    milestones_data = [
        [
            Paragraph("Phase ID", table_header),
            Paragraph("Milestone Description", table_header),
            Paragraph("Planned Start", table_header),
            Paragraph("Planned Finish", table_header),
            Paragraph("Duration", table_header),
            Paragraph("Status", table_header)
        ],
        [
            Paragraph("PH-01", table_cell),
            Paragraph("Substructure Excavation & North Diaphragm Shoring Wall", table_cell),
            Paragraph("2026-08-15", table_cell),
            Paragraph("2026-09-10", table_cell),
            Paragraph("26 days", table_cell),
            Paragraph("Verified Complete", table_cell)
        ],
        [
            Paragraph("PH-02", table_cell),
            Paragraph("Track Level Heavy Columns Cast in-situ (Grid A1 & A2)", table_cell),
            Paragraph("2026-09-01", table_cell),
            Paragraph("2026-09-25", table_cell),
            Paragraph("24 days", table_cell),
            Paragraph("Verified Complete", table_cell)
        ],
        [
            Paragraph("PH-03", table_cell),
            Paragraph("Concourse Pillar B1 & Mezzanine Longitudinal Transfer Beams", table_cell),
            Paragraph("2026-09-15", table_cell),
            Paragraph("2026-10-15", table_cell),
            Paragraph("30 days", table_cell),
            Paragraph("In Progress (85%)", table_cell)
        ],
        [
            Paragraph("PH-04", table_cell),
            Paragraph("Ticket Hall Suspended Slab Bay 1 Decking & Pouring", table_cell),
            Paragraph("2026-10-05", table_cell),
            Paragraph("2026-10-25", table_cell),
            Paragraph("20 days", table_cell),
            Paragraph("In Progress (35%)", table_cell)
        ],
        [
            Paragraph("PH-05", table_cell),
            Paragraph("Sub-Foundation Deep Pile Cap Pier 1 Foundation Rebar & Grouting", table_cell),
            Paragraph("2026-10-18", table_cell),
            Paragraph("2026-11-05", table_cell),
            Paragraph("18 days", table_cell),
            Paragraph("Scheduled", table_cell)
        ],
        [
            Paragraph("PH-06", table_cell),
            Paragraph("Superstructure Enclosure, Cladding & MEP Handover", table_cell),
            Paragraph("2026-11-05", table_cell),
            Paragraph("2026-11-30", table_cell),
            Paragraph("25 days", table_cell),
            Paragraph("Scheduled Handover", table_cell)
        ]
    ]

    m_table = Table(milestones_data, colWidths=[0.8 * inch, 2.7 * inch, 0.9 * inch, 0.9 * inch, 0.7 * inch, 1.0 * inch])
    m_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0284c7')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8fafc')])
    ]))
    story.append(m_table)
    story.append(Spacer(1, 14))

    # Section 2: BIM Element Breakdown & 4D Linkage
    story.append(Paragraph("2. Primary BIM Structural Elements & Bill of Milestones", section_title))
    story.append(Spacer(1, 6))

    elements_data = [
        [
            Paragraph("Element ID", table_header),
            Paragraph("Type", table_header),
            Paragraph("Spatial Zone / Grid", table_header),
            Paragraph("Planned Window", table_header),
            Paragraph("Critical Path", table_header)
        ],
        [Paragraph("WL-RET-01", table_cell), Paragraph("Wall", table_cell), Paragraph("Perimeter North / Shoring Line", table_cell), Paragraph("2026-08-15 → 2026-09-10", table_cell), Paragraph("Yes (Predecessor)", table_cell)],
        [Paragraph("COL-B1-01", table_cell), Paragraph("Column", table_cell), Paragraph("Concourse Level / Grid A-1", table_cell), Paragraph("2026-09-01 → 2026-09-20", table_cell), Paragraph("Yes", table_cell)],
        [Paragraph("COL-B1-02", table_cell), Paragraph("Column", table_cell), Paragraph("Concourse Level / Grid A-2", table_cell), Paragraph("2026-09-05 → 2026-09-25", table_cell), Paragraph("Yes", table_cell)],
        [Paragraph("COL-B1-03", table_cell), Paragraph("Column", table_cell), Paragraph("Concourse Level / Grid B-1", table_cell), Paragraph("2026-09-15 → 2026-10-02", table_cell), Paragraph("No", table_cell)],
        [Paragraph("BM-L1-01", table_cell), Paragraph("Beam", table_cell), Paragraph("Mezzanine Level / Spans A1-A2", table_cell), Paragraph("2026-09-25 → 2026-10-15", table_cell), Paragraph("Yes", table_cell)],
        [Paragraph("BM-L1-02", table_cell), Paragraph("Beam", table_cell), Paragraph("Mezzanine Level / Spans B1-B2", table_cell), Paragraph("2026-09-28 → 2026-10-12", table_cell), Paragraph("Yes", table_cell)],
        [Paragraph("SLB-L1-01", table_cell), Paragraph("Slab", table_cell), Paragraph("Ticket Hall Level / Bay 1", table_cell), Paragraph("2026-10-05 → 2026-10-25", table_cell), Paragraph("Yes", table_cell)],
        [Paragraph("FTG-P1-01", table_cell), Paragraph("Footing", table_cell), Paragraph("Sub-foundation Level / Pier 1", table_cell), Paragraph("2026-10-18 → 2026-11-05", table_cell), Paragraph("No", table_cell)]
    ]

    el_table = Table(elements_data, colWidths=[1.1 * inch, 0.9 * inch, 2.2 * inch, 1.8 * inch, 1.0 * inch])
    el_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0f172a')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8fafc')])
    ]))
    story.append(el_table)
    story.append(Spacer(1, 14))

    # Notes & Certification
    story.append(Paragraph("<b>Quality & Compliance Certification:</b> This plan schedule conforms to British Standard ISO 19650 and IFC 4D construction milestone sequencing. All dates are linked to photographic and drone survey evidence for automated AR verification.", body_style))

    doc.build(story)
    return output_path

if __name__ == "__main__":
    p = generate_sample_construction_plan_pdf()
    print("Generated sample PDF at:", p)
