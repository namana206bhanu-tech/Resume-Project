from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.graphics.shapes import Drawing, Circle, String

# Output path
OUT = r"C:/Users/Bhanu/outputs/sample_resume_final.pdf"

doc = SimpleDocTemplate(OUT, pagesize=A4, rightMargin=28,leftMargin=28, topMargin=28, bottomMargin=28)
styles = getSampleStyleSheet()

# Compact layout styles using Times
if 'Header' not in styles.byName:
    styles.add(ParagraphStyle(name='Header', fontName='Helvetica-Bold', fontSize=17, leading=18, spaceAfter=3))
if 'SubHeader' not in styles.byName:
    styles.add(ParagraphStyle(name='SubHeader', fontName='Helvetica-Bold', fontSize=10.5, leading=11, spaceAfter=2))
if 'Bullet' not in styles.byName:
    styles.add(ParagraphStyle(name='Bullet', fontName='Times-Roman', fontSize=10, leftIndent=12, leading=11))

styles['Normal'].fontName = 'Helvetica'
styles['Normal'].fontSize = 9.5
styles['Normal'].leading = 11

if 'Badge' not in styles.byName:
    styles.add(ParagraphStyle(name='Badge', fontName='Times-Bold', fontSize=9, leading=10, textColor=colors.white, alignment=TA_LEFT, spaceAfter=2))

story = []

# Header block
name_para = Paragraph('Rahul Sharma', ParagraphStyle('HeaderName', parent=styles['Header'], fontName='Times-Bold', fontSize=18, leading=20, alignment=TA_LEFT, textColor=colors.white))
title_para = Paragraph('Data Scientist / Machine Learning Engineer | Bangalore, India', ParagraphStyle('HeaderTitle', parent=styles['Normal'], fontName='Times-Roman', fontSize=10.5, leading=12, textColor=colors.white))
contact_para = Paragraph('Phone: +91-98XXXXXXX • Email: rahul.sharma@example.com', styles['Normal'])
projects_para = Paragraph('Hosted projects: https://github.com/rahulsharma-ds • https://www.kaggle.com/rahulsharma', styles['Normal'])

header_table = Table([[name_para, '']], colWidths=[350,80])
header_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (0,0), colors.HexColor('#0B3954')),
    ('BACKGROUND', (1,0), (1,0), colors.HexColor('#0B3954')),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#062028')),
]))

story.append(header_table)
story.append(Spacer(1, 4))
story.append(contact_para)
story.append(Spacer(1, 4))
story.append(projects_para)
story.append(Spacer(1, 8))

# Icon-like badges using Drawings
# Create small PNG icon badges using Pillow and embed them
from PIL import Image, ImageDraw, ImageFont
import os

BADGE_DIR = os.path.dirname(OUT)
gh_path = os.path.join(BADGE_DIR, 'badge_github.png')
kg_path = os.path.join(BADGE_DIR, 'badge_kaggle.png')

def create_badge_image(path, text, bgcolor):
    size = (40, 40)
    img = Image.new('RGBA', size, (0,0,0,0))
    draw = ImageDraw.Draw(img)
    # Draw circle
    draw.ellipse((0,0,size[0]-1,size[1]-1), fill=bgcolor)
    try:
        fnt = ImageFont.truetype('arial.ttf', 12)
    except Exception:
        fnt = ImageFont.load_default()
    try:
        w, h = fnt.getsize(text)
    except Exception:
        # fallback approximate
        w, h = (len(text)*6, 10)
    draw.text(((size[0]-w)/2, (size[1]-h)/2), text, font=fnt, fill=(255,255,255))
    img.save(path)

create_badge_image(gh_path, 'GH', (36,41,46))
create_badge_image(kg_path, 'KG', (32,167,224))

from reportlab.platypus import Image as RLImage
gh_img = RLImage(gh_path, width=18, height=18)
kg_img = RLImage(kg_path, width=18, height=18)

badge_table = Table([[gh_img, Paragraph('<a href="https://github.com/rahulsharma-ds"> GitHub</a>', styles['Normal']), kg_img, Paragraph('<a href="https://www.kaggle.com/rahulsharma"> Kaggle</a>', styles['Normal'])]], colWidths=[20,110,20,110])
badge_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LEFTPADDING', (0,0), (-1,-1), 0),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(badge_table)
story.append(Spacer(1, 6))

# Helper to add section header with background
def add_section(title):
    sec = Paragraph(title, ParagraphStyle('SecH', parent=styles['SubHeader'], fontSize=10.5, leading=12, textColor=colors.white))
    t = Table([[sec]], colWidths=[470])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), colors.HexColor('#205072')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)
    story.append(Spacer(1,4))

# Summary
add_section('Summary')
summary = "Data Scientist with 3+ years' experience building ML pipelines and production models for e-commerce and fintech. Expertise in Python, scikit-learn, TensorFlow, SQL, and AWS; delivered a recommendation engine that increased conversion by 12%."
story.append(Paragraph(summary, styles['Normal']))
story.append(Spacer(1,6))

# Work Experience
add_section('Work Experience')
story.append(Paragraph('<b>FinEdge Analytics</b> — Data Scientist (07/2022 – Present)', styles['Normal']))
exp1 = [
    'Led design and deployment of an end-to-end recommendation engine (Python, AWS, Docker) that increased cross-sell revenue by 12% in six months.',
    'Built feature store and automated ETL pipelines with Airflow reducing data-prep time by 60%.',
    'Implemented A/B testing framework and model monitoring (Prometheus), reducing model drift incidents by 40%.'
]
for b in exp1:
    story.append(Paragraph('• ' + b, styles['Bullet']))
story.append(Spacer(1,6))

story.append(Paragraph('<b>InnoTech Labs</b> — ML Intern (01/2021 – 06/2022)', styles['Normal']))
exp2 = ['Trained NLP intent-classification models using BERT, improving intent detection F1 from 0.73 to 0.86.', 'Automated model retraining and CI/CD for models using GitHub Actions and Docker.']
for b in exp2:
    story.append(Paragraph('• ' + b, styles['Bullet']))
story.append(Spacer(1,6))

# Projects
add_section('Projects')
proj1 = '<b>Customer Churn Prediction</b> — Simplilearn Capstone (Python, scikit-learn, XGBoost, AWS) — Built pipeline from data ingestion to deployment; achieved AUC 0.89.'
story.append(Paragraph(proj1, styles['Normal']))
story.append(Spacer(1,4))
proj2 = '<b>Sales Forecasting Pipeline</b> — (LSTM, TensorFlow) — Developed sequence model and deployed a REST API; MAPE reduced to 8.5%.'
story.append(Paragraph(proj2, styles['Normal']))
story.append(Spacer(1,4))
proj3 = '<b>Real-time Anomaly Detection</b> — (Kafka, Spark, PyTorch) — Built streaming anomaly detection; detected anomalies within 2s latency.'
story.append(Paragraph(proj3, styles['Normal']))
story.append(Spacer(1,6))

# Education
add_section('Education')
edu = ['B.Tech, Computer Science — National Institute of Technology, Trichy (2017–2021) — CGPA: 8.2/10', '12th (CBSE) — St. Xavier\'s School — 92%', '10th (CBSE) — St. Xavier\'s School — 95%']
for e in edu:
    story.append(Paragraph(e, styles['Normal']))
story.append(Spacer(1,6))

# Skills
add_section('Technical Skills')
sk = ['Python, SQL, R, JavaScript', 'scikit-learn, TensorFlow, PyTorch, XGBoost', 'pandas, NumPy, Spark, Airflow, Docker, Git, MLflow, AWS', 'Tableau, Matplotlib, Seaborn']
for s in sk:
    story.append(Paragraph(s, styles['Normal']))
story.append(Spacer(1,6))

# Certifications
add_section('Certifications')
certs = ['Simplilearn — Post Graduate Program in Data Science (06/2024) — ID: SL-DS-2024-1234', 'Coursera — Machine Learning (05/2022)', 'AWS — ML Specialty (02/2024)']
for c in certs:
    story.append(Paragraph(c, styles['Normal']))
story.append(Spacer(1,6))

# Awards
add_section('Awards & Achievements')
aw = ['1st Place, City Data Hackathon — Real-time Anomaly Detection (2023)', 'Merit Scholarship (NIT Trichy)']
for a in aw:
    story.append(Paragraph('• ' + a, styles['Bullet']))

# Build PDF
try:
    doc.build(story)
    print('PDF generated:', OUT)
except Exception as e:
    print('PDF generation failed:', repr(e))
