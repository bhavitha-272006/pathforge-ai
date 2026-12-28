# ai_generator.py
# PDF export using ReportLab.
# Single _build_pdf() builder used by both generate_pdf() and generate_pdf_bytes().
# Accepts the new nodes[] format; falls back to legacy skills[] via converters.

from flask import make_response
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import io
from datetime import datetime

# ── Colour palette ─────────────────────────────────────────────────────────────
PURPLE      = colors.HexColor("#7F77DD")
PURPLE_DARK = colors.HexColor("#3C3489")
TEAL        = colors.HexColor("#1D9E75")
AMBER       = colors.HexColor("#E89A0C")
LIGHT_GRAY  = colors.HexColor("#F3F4F6")
MID_GRAY    = colors.HexColor("#6B7280")
DARK        = colors.HexColor("#111827")
WHITE       = colors.white

STATUS_COLORS = {
    "done":        colors.HexColor("#2e9e6b"),
    "in_progress": colors.HexColor("#E89A0C"),
    "skipped":     colors.HexColor("#9CA3AF"),
    "not_started": None,
}


def _status_label(status: str) -> str:
    return {
        "done":        "✓ Done",
        "in_progress": "⏳ In Progress",
        "skipped":     "⟶ Skipped",
        "not_started": "",
    }.get(status, "")


def _build_pdf(roadmap: dict, buffer, progress_map: dict = None):
    """
    Core PDF builder — shared by generate_pdf() and generate_pdf_bytes().

    Args:
        roadmap     : new-format roadmap dict (nodes[]) OR legacy skills[] dict
        buffer      : writable bytes buffer
        progress_map: {node_id: status} or None — adds status to each node row
    """
    if progress_map is None:
        progress_map = {}

    # Support both formats
    from converters import nodes_to_skills, skills_to_nodes
    from roadmap_schedule import apply_schedule_estimate
    if "nodes" not in roadmap:
        roadmap = skills_to_nodes(roadmap)
    if "schedule_estimate" not in roadmap:
        roadmap = apply_schedule_estimate(
            roadmap, progress_map, roadmap.get("hours_per_day", 2)
        )
    legacy = nodes_to_skills(roadmap)        # always gives skills[] view
    has_nodes = "nodes" in roadmap

    career = roadmap.get("career", roadmap.get("goal", "Career"))
    level  = roadmap.get("level", "")
    dur    = roadmap.get("duration", "")
    hpd    = roadmap.get("hours_per_day", 2)
    source = roadmap.get("source", "curated")

    doc = SimpleDocTemplate(
        buffer, pagesize=A4,
        rightMargin=2*cm, leftMargin=2*cm,
        topMargin=2*cm, bottomMargin=2*cm,
        title=f"{career} Roadmap",
    )
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle("CT", parent=styles["Title"], fontSize=24,
        textColor=PURPLE_DARK, spaceAfter=6, fontName="Helvetica-Bold")
    subtitle_style = ParagraphStyle("Sub", parent=styles["Normal"],
        fontSize=11, textColor=MID_GRAY, spaceAfter=4)
    section_style = ParagraphStyle("Sec", parent=styles["Heading2"],
        fontSize=13, textColor=PURPLE_DARK, spaceBefore=14, spaceAfter=6,
        fontName="Helvetica-Bold")
    main_node_style = ParagraphStyle("MN", parent=styles["Heading3"],
        fontSize=11, textColor=DARK, spaceBefore=10, spaceAfter=2,
        fontName="Helvetica-Bold")
    sub_node_style = ParagraphStyle("SN", parent=styles["Normal"],
        fontSize=10, textColor=DARK, spaceBefore=4, spaceAfter=1,
        fontName="Helvetica-Bold", leftIndent=14)
    body_style = ParagraphStyle("Body", parent=styles["Normal"],
        fontSize=9, textColor=DARK, spaceAfter=3, leading=14)
    bullet_style = ParagraphStyle("Bullet", parent=styles["Normal"],
        fontSize=9, textColor=DARK, leftIndent=14, spaceAfter=2,
        leading=13, bulletIndent=4)
    sub_bullet_style = ParagraphStyle("SubBullet", parent=styles["Normal"],
        fontSize=8, textColor=MID_GRAY, leftIndent=28, spaceAfter=1, leading=12)
    label_style = ParagraphStyle("Label", parent=styles["Normal"],
        fontSize=8, textColor=MID_GRAY, spaceAfter=1)

    story = []

    # ── Header ──────────────────────────────────────────────────────────────────
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("✦ PathForge AI", ParagraphStyle("Brand",
        parent=styles["Normal"], fontSize=9, textColor=PURPLE,
        spaceAfter=8, fontName="Helvetica-Bold")))
    story.append(Paragraph(career, title_style))
    finish_date = roadmap["schedule_estimate"]["finish_date_display"]
    story.append(Paragraph(
        f"{level} · {dur} · {roadmap['pace'].title()} ({hpd} hrs/day) · Estimated finish: {finish_date}",
        subtitle_style,
    ))

    source_label = "AI Generated" if source in ("ai", "ai_cached") else "Curated Roadmap"
    story.append(Paragraph(
        f"Source: {source_label}  |  Generated: {datetime.now().strftime('%d %b %Y')}",
        label_style))
    story.append(Spacer(1, 0.3*cm))
    story.append(HRFlowable(width="100%", thickness=2, color=PURPLE, spaceAfter=10))

    # ── Summary table ──────────────────────────────────────────────────────────
    if has_nodes:
        node_count = sum(1 + len(n.get("subs", [])) for n in roadmap.get("nodes", []))
        skill_count_str = f"{len(roadmap['nodes'])} topics / {node_count} nodes"
    else:
        skill_count_str = str(len(legacy.get("skills", [])))

    summary_data = [
        ["Goal", "Level", "Duration", "Daily Hours", "Topics"],
        [career, level, dur, f"{hpd} hrs", skill_count_str],
    ]
    t = Table(summary_data, colWidths=[4*cm, 2.8*cm, 2.8*cm, 2.5*cm, 3*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), PURPLE), ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"), ("FONTSIZE", (0,0), (-1,0), 8),
        ("FONTSIZE", (0,1), (-1,1), 9), ("BACKGROUND", (0,1), (-1,1), LIGHT_GRAY),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#D1D5DB")),
        ("ALIGN", (0,0), (-1,-1), "CENTER"), ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ]))
    story.append(t)
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("Learning Roadmap", section_style))

    # ── Nodes (new format) ─────────────────────────────────────────────────────
    if has_nodes:
        for i, node in enumerate(roadmap.get("nodes", []), 1):
            nstatus = progress_map.get(node["id"], "not_started")
            slabel  = _status_label(nstatus)
            sc      = STATUS_COLORS.get(nstatus)

            # Main node header row
            status_txt = Paragraph(slabel, ParagraphStyle("St", parent=styles["Normal"],
                fontSize=8, textColor=(sc if sc else MID_GRAY), alignment=2))
            sh = Table([[
                Paragraph(f"{i}. {node.get('t', '')}", main_node_style),
                status_txt,
            ]], colWidths=[11*cm, 6*cm])
            sh.setStyle(TableStyle([
                ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                ("TOPPADDING", (0,0), (-1,-1), 6),
                ("BOTTOMPADDING", (0,0), (-1,-1), 2),
                ("LINEBELOW", (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
            ]))
            story.append(sh)

            if node.get("time"):
                story.append(Paragraph(f"Estimated time: {node['time']}", label_style))
            if node.get("d"):
                story.append(Paragraph(node["d"], body_style))

            if node.get("res"):
                story.append(Paragraph("Free Resources:", label_style))
                for r in node["res"]:
                    title, url = r[0], r[1]
                    story.append(Paragraph(
                        f'<link href="{url}" color="#7F77DD">{title}</link>',
                        bullet_style))

            # Sub-topics
            for j, sub in enumerate(node.get("subs", []), 1):
                ss = progress_map.get(sub["id"], "not_started")
                sl = _status_label(ss)
                sc2 = STATUS_COLORS.get(ss)
                label_txt = f"  {i}.{j}  {sub.get('t', '')}"
                if sl:
                    label_txt += f"  [{sl}]"
                story.append(Paragraph(label_txt, sub_node_style))
                if sub.get("time"):
                    story.append(Paragraph(f"       {sub['time']}", sub_bullet_style))
                if sub.get("d"):
                    story.append(Paragraph(f"       {sub['d']}", sub_bullet_style))
                for r in sub.get("res", []):
                    story.append(Paragraph(
                        f'       <link href="{r[1]}" color="#7F77DD">{r[0]}</link>',
                        sub_bullet_style))

            story.append(Spacer(1, 0.2*cm))

    else:
        # ── Legacy skills[] fallback ─────────────────────────────────────────
        for i, skill in enumerate(legacy.get("skills", []), 1):
            sh = Table([[
                Paragraph(f"{i}. {skill['name']}", main_node_style),
                Paragraph(skill.get("duration", ""), ParagraphStyle("Dur",
                    parent=styles["Normal"], fontSize=8, textColor=PURPLE, alignment=2)),
            ]], colWidths=[13*cm, 4*cm])
            sh.setStyle(TableStyle([
                ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                ("TOPPADDING", (0,0), (-1,-1), 6),
                ("BOTTOMPADDING", (0,0), (-1,-1), 2),
                ("LINEBELOW", (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
            ]))
            story.append(sh)
            if skill.get("topics"):
                story.append(Paragraph("Topics:", label_style))
                story.append(Paragraph("  •  ".join(skill["topics"]), body_style))
            if skill.get("tasks"):
                story.append(Paragraph("Hands-on Tasks:", label_style))
                for task in skill["tasks"]:
                    story.append(Paragraph(f"▸  {task}", bullet_style))
            if skill.get("resources"):
                story.append(Paragraph("Resources:", label_style))
                for res in skill["resources"]:
                    story.append(Paragraph(
                        f'<link href="{res["url"]}" color="#7F77DD">{res["title"]}</link>',
                        bullet_style))
            story.append(Spacer(1, 0.2*cm))

    # ── Projects & Portfolio ─────────────────────────────────────────────────────
    try:
        from models import UserProject
        roadmap_id = roadmap.get("_roadmap_id")
        user_id = roadmap.get("_user_id")
        if roadmap_id and user_id:
            user_projs = UserProject.query.filter_by(
                user_id=user_id, roadmap_id=roadmap_id
            ).filter(UserProject.status.in_(["started", "done"])).all()
            if user_projs:
                story.append(Spacer(1, 0.4*cm))
                story.append(Paragraph("Projects & Portfolio", section_style))
                for up in user_projs:
                    node_title = up.node_id.replace("-", " ").title()
                    status_label_map = {"started": "In Progress", "done": "Done"}
                    proj_label = f"Project {up.project_index + 1} — {node_title} [{status_label_map.get(up.status, up.status)}]"
                    story.append(Paragraph(proj_label, main_node_style))
                    if up.github_url:
                        story.append(Paragraph(
                            f'  GitHub: <link href="{up.github_url}" color="#7F77DD">{up.github_url}</link>',
                            bullet_style))
                    story.append(Spacer(1, 0.1*cm))
    except Exception:
        pass  # Projects section is optional — never break PDF generation

    # ── Footer ──────────────────────────────────────────────────────────────────
    story.append(Spacer(1, 0.5*cm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=MID_GRAY))
    story.append(Spacer(1, 0.2*cm))
    story.append(Paragraph(
        "Generated by PathForge AI  |  Your personalized career roadmap generator",
        ParagraphStyle("Footer", parent=styles["Normal"],
                       fontSize=8, textColor=MID_GRAY, alignment=1)))
    doc.build(story)


def generate_pdf(roadmap: dict, progress_map: dict = None):
    """Generate PDF and return a Flask Response for download."""
    buffer = io.BytesIO()
    _build_pdf(roadmap, buffer, progress_map)
    buffer.seek(0)
    career = roadmap.get("career", roadmap.get("goal", "Roadmap"))
    filename = f"{career.replace(' ', '_')}_Roadmap.pdf"
    response = make_response(buffer.read())
    response.headers["Content-Type"]        = "application/pdf"
    response.headers["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


def generate_pdf_bytes(roadmap: dict, progress_map: dict = None) -> bytes:
    """Generate PDF and return raw bytes (for email attachment)."""
    buffer = io.BytesIO()
    _build_pdf(roadmap, buffer, progress_map)
    buffer.seek(0)
    return buffer.read()
