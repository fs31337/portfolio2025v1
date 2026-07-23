from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "cv" / "Franco-Salina-CV.pdf"
FONT_DIR = ROOT / "assets" / "fonts"

INK = colors.HexColor("#111118")
MUTED = colors.HexColor("#5E5E68")
ACCENT = colors.HexColor("#E6372F")
LINE = colors.HexColor("#D9D8D3")


def register_fonts():
    pdfmetrics.registerFont(
        TTFont("Montserrat", FONT_DIR / "Montserrat-VariableFont_wght.ttf")
    )
    pdfmetrics.registerFont(
        TTFont("Montserrat-SemiBold", FONT_DIR / "Montserrat-SemiBold.ttf")
    )
    pdfmetrics.registerFont(
        TTFont("Montserrat-ExtraBold", FONT_DIR / "Montserrat-ExtraBold.ttf")
    )


def styles():
    base = getSampleStyleSheet()
    return {
        "name": ParagraphStyle(
            "Name",
            parent=base["Normal"],
            fontName="Montserrat-ExtraBold",
            fontSize=24,
            leading=27,
            textColor=INK,
            alignment=TA_CENTER,
            spaceAfter=2,
        ),
        "role": ParagraphStyle(
            "Role",
            parent=base["Normal"],
            fontName="Montserrat-SemiBold",
            fontSize=10,
            leading=13,
            textColor=ACCENT,
            alignment=TA_CENTER,
            uppercase=True,
            spaceAfter=7,
        ),
        "contact": ParagraphStyle(
            "Contact",
            parent=base["Normal"],
            fontName="Montserrat",
            fontSize=7.7,
            leading=11,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceAfter=2,
        ),
        "section": ParagraphStyle(
            "Section",
            parent=base["Heading2"],
            fontName="Montserrat-ExtraBold",
            fontSize=10,
            leading=12,
            textColor=INK,
            uppercase=True,
            spaceBefore=8,
            spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Montserrat",
            fontSize=8.3,
            leading=12.2,
            textColor=INK,
            spaceAfter=3,
        ),
        "job": ParagraphStyle(
            "Job",
            parent=base["BodyText"],
            fontName="Montserrat-SemiBold",
            fontSize=9,
            leading=12,
            textColor=INK,
            spaceBefore=4,
            spaceAfter=1,
        ),
        "date": ParagraphStyle(
            "Date",
            parent=base["BodyText"],
            fontName="Montserrat",
            fontSize=7.5,
            leading=10,
            textColor=MUTED,
            spaceAfter=2,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["BodyText"],
            fontName="Montserrat",
            fontSize=8,
            leading=11.2,
            leftIndent=10,
            firstLineIndent=-6,
            bulletIndent=0,
            textColor=INK,
            spaceAfter=1.8,
        ),
        "skills": ParagraphStyle(
            "Skills",
            parent=base["BodyText"],
            fontName="Montserrat",
            fontSize=8,
            leading=12,
            textColor=INK,
            spaceAfter=3,
        ),
        "footer": ParagraphStyle(
            "Footer",
            parent=base["Normal"],
            fontName="Montserrat",
            fontSize=7,
            textColor=MUTED,
            alignment=TA_CENTER,
        ),
    }


def section(title, s):
    return [
        Paragraph(title, s["section"]),
        HRFlowable(width="100%", thickness=0.6, color=LINE, spaceAfter=3),
    ]


def bullets(items, s):
    return [
        Paragraph(f"• {item}", s["bullet"])
        for item in items
    ]


def job(title, dates, items, s):
    content = [
        Paragraph(title, s["job"]),
        Paragraph(dates, s["date"]),
        *bullets(items, s),
    ]
    return KeepTogether(content)


def project(title, summary, stack, s):
    return KeepTogether(
        [
            Paragraph(title, s["job"]),
            Paragraph(summary, s["body"]),
            Paragraph(f"<b>Tecnologías:</b> {stack}", s["skills"]),
        ]
    )


def education(title, detail, s):
    return KeepTogether(
        [
            Paragraph(title, s["job"]),
            Paragraph(detail, s["date"]),
        ]
    )


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 14 * mm, A4[0] - 18 * mm, 14 * mm)
    canvas.setFont("Montserrat", 7)
    canvas.setFillColor(MUTED)
    canvas.drawCentredString(
        A4[0] / 2,
        9.5 * mm,
        f"Franco Salina · Frontend Developer · Página {doc.page}",
    )
    canvas.restoreState()


def build():
    register_fonts()
    s = styles()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=15 * mm,
        bottomMargin=19 * mm,
        title="Franco Salina — Frontend Developer",
        author="Franco Salina",
        subject="Currículum Vitae",
        creator="Franco Salina Portfolio",
    )

    story = [
        Paragraph("Franco Salina", s["name"]),
        Paragraph("Frontend Developer · React & React Native", s["role"]),
        Paragraph(
            'Buenos Aires, Argentina · +54 11 2258 3093 · '
            '<link href="mailto:francodamiansalina@gmail.com" '
            'color="#5E5E68">francodamiansalina@gmail.com</link>',
            s["contact"],
        ),
        Paragraph(
            '<link href="https://fs31337.github.io/portfolio2025v1/" '
            'color="#E6372F">Portfolio</link> · '
            '<link href="https://www.linkedin.com/in/franco-salina-a96543401/" '
            'color="#E6372F">LinkedIn</link> · '
            '<link href="https://github.com/fs31337" color="#E6372F">GitHub</link>',
            s["contact"],
        ),
        Spacer(1, 4),
        *section("Perfil profesional", s),
        Paragraph(
            "Desarrollador Frontend con más de 3 años de experiencia creando y "
            "evolucionando productos web y mobile. Especializado en React, React "
            "Native y TypeScript, con experiencia en aplicaciones offline, "
            "geolocalización, lectura QR, pagos, bases de datos locales e "
            "integración de servicios. Orientado a interfaces claras, componentes "
            "reutilizables y mejora continua de la calidad del producto.",
            s["body"],
        ),
        *section("Experiencia profesional", s),
        job(
            "React Native Developer · Incite",
            "Enero 2024 — Marzo 2025",
            [
                "Desarrollo de componentes reutilizables y flujos de negocio para aplicaciones móviles.",
                "Modelado e integración de datos con Amplify, PostgreSQL y WatermelonDB.",
                "Integración de Google Pay para suscripciones, cámara, escáner QR y Google Maps.",
                "Trabajo con TypeScript, Redux y diseños provistos en Figma.",
            ],
            s,
        ),
        job(
            "Android Native Developer (Java) · Incite",
            "Marzo 2023 — Noviembre 2024",
            [
                "Modernización de una aplicación industrial e implementación de persistencia local con Room.",
                "Sincronización de datos con Retrofit y RxJava para operación en escenarios offline.",
                "Integración de Zebra RFID SDK y actualización de Android y dependencias del proyecto.",
                "Organización de lógica con ViewModel y LiveData y optimización de consultas SQL.",
            ],
            s,
        ),
        job(
            "Frontend Developer · Chiper",
            "Septiembre 2021 — Enero 2023",
            [
                "Desarrollo y refactorización de componentes para ERP, e-commerce web y aplicación mobile.",
                "Implementación de nuevas interfaces, integraciones backend y pruebas unitarias.",
                "Participación en la migración de una arquitectura monolítica hacia microservicios.",
                "Trabajo con React, React Native, TypeScript, Redux, Next.js, Jest y React Testing Library.",
            ],
            s,
        ),
        job(
            "Administrativo Logístico · Luvik S.A.",
            "Marzo 2018 — Febrero 2020",
            [
                "Coordinación de repartos, facturación y comunicación con choferes y clientes.",
            ],
            s,
        ),
        PageBreak(),
        *section("Proyectos destacados", s),
        project(
            "Limpio · Gestión integral para producción y ventas",
            "Aplicación web responsive para administrar inventario, compras, "
            "preparación, envasado, costos y ventas de un emprendimiento de limpieza.",
            "React, Firebase, diseño responsive",
            s,
        ),
        project(
            "Control53 · Operación y seguimiento de limpieza",
            "Herramienta mobile-first para organizar tareas de taller, administrar "
            "operarios y registrar trabajos por interno y categoría.",
            "React, Firebase, mobile-first",
            s,
        ),
        project(
            "SiloReal · Gestión agropecuaria",
            "Participación en funcionalidades de geolocalización, lectura QR, "
            "actualización de interfaz y pruebas para una aplicación de gestión de silobolsas.",
            "React Native, TypeScript, Google Maps, Jest",
            s,
        ),
        *section("Formación", s),
        education(
            "QA Testing · Coderhouse",
            "Próximo inicio · 2026",
            s,
        ),
        education(
            "Full Stack Web Developer · Henry Bootcamp",
            "Marzo 2021 — Agosto 2021",
            s,
        ),
        education(
            "UX/UI Design · Coderhouse",
            "Marzo 2021 — Agosto 2021",
            s,
        ),
        education(
            "Licenciatura en Sistemas · Universidad Nacional de General Sarmiento",
            "Un año cursado · Carrera en pausa",
            s,
        ),
        *section("Tecnologías", s),
        Paragraph(
            "<b>Frontend y mobile:</b> React, React Native, TypeScript, JavaScript, "
            "HTML, CSS, Redux, Next.js, Android/Java",
            s["skills"],
        ),
        Paragraph(
            "<b>Datos y backend:</b> Firebase, Amplify, Node.js, Express, REST APIs, "
            "PostgreSQL, SQL, SQLite, Room, WatermelonDB",
            s["skills"],
        ),
        Paragraph(
            "<b>Testing y herramientas:</b> Jest, React Testing Library, Git, Figma, "
            "Google Maps, Zebra RFID SDK",
            s["skills"],
        ),
        *section("Idiomas", s),
        Paragraph(
            "<b>Español:</b> nativo &nbsp;&nbsp;·&nbsp;&nbsp; "
            "<b>Inglés:</b> C2 Proficient — certificado EF SET",
            s["skills"],
        ),
    ]

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(OUTPUT)


if __name__ == "__main__":
    build()
