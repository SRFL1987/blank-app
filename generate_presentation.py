#!/usr/bin/env python3
"""
Incident Investigation Report - Tanker Rollover & Manhole Failure
Generates a professional PowerPoint presentation with slides, layouts, image placeholders, and speaker notes
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from PIL import Image, ImageDraw, ImageFont
import os

# Create placeholder images
def create_placeholder_image(filename, text, width=800, height=600, bg_color=(200, 200, 200)):
    """Create a placeholder image with text"""
    img = Image.new('RGB', (width, height), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to basic if not available
    try:
        font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    # Calculate text position (center)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    position = ((width - text_width) // 2, (height - text_height) // 2)
    
    # Draw text
    draw.text(position, text, fill=(50, 50, 50), font=font)
    
    # Save image
    img.save(filename)
    print(f"Created placeholder: {filename}")

# Create all placeholder images
def create_all_placeholders():
    """Create all required placeholder images"""
    placeholders = {
        "cover_photo.jpg": "INCIDENT SCENE\nTanker Rollover",
        "closeup_manhole.jpg": "MANHOLE DAMAGE\nClose-up View",
        "tank_side.jpg": "TANK SIDE VIEW\nStructural Damage",
        "cabin_view.jpg": "CABIN VIEW\nDriver Area",
        "leakage_pattern.jpg": "LEAKAGE PATTERN\nSpill Area",
        "skid_marks.jpg": "SKID MARKS\nRoad Evidence",
        "timeline_diagram.png": "INCIDENT TIMELINE\nChronology Diagram"
    }
    
    for filename, text in placeholders.items():
        if not os.path.exists(filename):
            create_placeholder_image(filename, text)

# Presentation data
presentation_data = {
    "title": "INCIDENT INVESTIGATION REPORT - Tanker Rollover & Manhole Failure",
    "metadata": {
        "vehicle": "Scania 113H",
        "load": "18,000 L / 22,000 L (≈82%)",
        "report_type": "Safety / HSE / Insurance"
    },
    "slides": [
        {
            "id": 1,
            "title": "INCIDENT INVESTIGATION REPORT",
            "subtitle": "Tanker Rollover & Manhole Failure — [تاريخ] — [الموقع]",
            "bullets": [],
            "image": "cover_photo.jpg",
            "notes": "افتتح بالتحية واذكر هدف العرض: عرض نتائج التحقيق، الأسباب، والتحفظات الوقائية."
        },
        {
            "id": 2,
            "title": "Executive Summary",
            "bullets": [
                "شاحنة صهريج Scania 113H انقلبت وحصل تسرب حمولة 18,000 لتر.",
                "تلف هيكلي للتانك وانفصال معظم غطايات الـ manholes.",
                "لا إصابات بشرية (عدّل بحسب الواقع)."
            ],
            "notes": "اذكر بإيجاز النتائج وأهمية التوصيات لتجنيب تكرار الحوادث."
        },
        {
            "id": 3,
            "title": "Incident Chronology",
            "bullets": [
                "سير عادي → مناورة/فرملة مفاجئة",
                "Sloshing للسائل → ارتفاع مركز الثقل",
                "ميل وانقلاب → انزلاق → انفصال الغطايات"
            ],
            "image": "timeline_diagram.png",
            "notes": "اشرح كل نقطة مع الإشارة لأدلة الصور."
        },
        {
            "id": 4,
            "title": "Site Photos Overview",
            "bullets": ["Photos: rollover view, tank orientation, leakage"],
            "image_grid": ["tank_side.jpg", "cabin_view.jpg", "leakage_pattern.jpg", "skid_marks.jpg"],
            "notes": "أشر إلى أماكن الضرر الرئيسية في الصور."
        },
        {
            "id": 5,
            "title": "Physical Evidence",
            "bullets": [
                "صدأ وتآكل حول الفتحات",
                "حواف ممزقة للـ manholes",
                "مسارات انزلاق واضحة وآثار احتكاك"
            ],
            "image": "closeup_manhole.jpg",
            "notes": "فسّر كيف تربط الأدلة بكل سبب."
        },
        {
            "id": 6,
            "title": "Why Manholes Failed",
            "bullets": [
                "ضغط داخلي لحظي نتيجة Sloshing",
                "اصطدام أرضي مباشر بالفتحات أثناء الانقلاب",
                "ضعف المعدن/تآكل حول الحواف"
            ],
            "notes": "استخدم رسم بسيط لقوة السائل على الغطاء لتوضيح الفكرة."
        },
        {
            "id": 7,
            "title": "Root Causes",
            "bullets": [
                "Primary: Sloshing بسبب تعبئة جزئية (≈82%)",
                "Secondary: ضعف هيكلي (Corrosion + loose fasteners)",
                "Immediate: مناورة مفاجئة / فرملة قوية أو خروج للعجلة"
            ],
            "notes": "اذكر نسب احتمال كل سبب بإيجاز."
        },
        {
            "id": 8,
            "title": "Contributing Factors",
            "bullets": [
                "قيادة ليلية (رؤية منخفضة)",
                "كتف رملي ساهم في فقدان السيطرة",
                "نقص تدريب السائق على صهاريج السوائل"
            ],
            "notes": "قدم مثال عملي."
        },
        {
            "id": 9,
            "title": "Environmental Impact & Immediate Actions",
            "bullets": [
                "تسرب للتربة — اقتراح إزالة 20–30 سم من التربة الملوثة",
                "إجراءات أمان فورية: عزل، منع شرر، تفريغ تانك"
            ],
            "notes": "اذكر شركات تنظيف بيئي أو إجراءات طوارئ عامة."
        },
        {
            "id": 10,
            "title": "Corrective & Preventive Actions (CAPA)",
            "bullets": [
                "Immediate: تأمين، تفريغ، فحص إطارات وفرامل",
                "Short-term: استبدال غطايات، UT thickness test، إصلاح baffles",
                "Long-term: تركيب Manhole Guards، برامج صيانة، تدريب سائقين"
            ],
            "notes": "أضف جدول زمني للتنفيذ (0–7،7–30،30–90 يوم)."
        },
        {
            "id": 11,
            "title": "HSE Checklist",
            "bullets": [
                "فحص غطايات قبل الرحلة",
                "تحقق من وجود baffles سليمة",
                "تسجيل مستوى التحميل مقابل السعة",
                "توقيع السائق على الChecklist"
            ],
            "notes": "ضع نموذج صغير قابل للطباعة."
        },
        {
            "id": 12,
            "title": "Recommendations & Conclusion",
            "bullets": [
                "منع تشغيل الصهاريج المتآكلة",
                "اعتماد سرعة خاصة (≤60 كم/س) للصهاريج المحملة",
                "برنامج تدريبي لتقليل Sloshing incidents"
            ],
            "notes": "اطلب موافقة تنفيذ الإجراءات ومراجعة خلال 30 يوم."
        },
        {
            "id": 13,
            "title": "Appendix — Photos (Full Size)",
            "bullets": ["Attach high resolution images with captions"],
            "attachments": ["cover_photo.jpg", "closeup_manhole.jpg", "tank_side.jpg", 
                          "cabin_view.jpg", "leakage_pattern.jpg", "skid_marks.jpg"],
            "notes": "تأكد من تسمية كل صورة وتاريخ الالتقاط."
        },
        {
            "id": 14,
            "title": "Sign-off",
            "bullets": ["Prepared by: [اسم المحقق] — Position — Contact"],
            "notes": "اطلب توقيع مدير السلامة وختم المؤسسة."
        }
    ]
}

def add_title_slide(prs, slide_data, metadata):
    """Add title slide with image"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # Add background color
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(20, 40, 80)  # Dark blue
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = slide_data["title"]
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    title_para.alignment = PP_ALIGN.CENTER
    
    # Add subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = slide_data["subtitle"]
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(20)
    subtitle_para.font.color.rgb = RGBColor(200, 200, 200)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # Add metadata
    meta_text = f"Vehicle: {metadata['vehicle']} | Load: {metadata['load']} | Type: {metadata['report_type']}"
    meta_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(0.5))
    meta_frame = meta_box.text_frame
    meta_frame.text = meta_text
    meta_para = meta_frame.paragraphs[0]
    meta_para.font.size = Pt(14)
    meta_para.font.color.rgb = RGBColor(180, 180, 180)
    meta_para.alignment = PP_ALIGN.CENTER
    
    # Add image if exists
    if "image" in slide_data and os.path.exists(slide_data["image"]):
        slide.shapes.add_picture(slide_data["image"], Inches(2.5), Inches(5), width=Inches(5))
    
    # Add notes
    if "notes" in slide_data:
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]

def add_content_slide(prs, slide_data):
    """Add content slide with bullets and optional image"""
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank layout
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = slide_data["title"]
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(20, 40, 80)
    
    # Add separator line
    line = slide.shapes.add_shape(
        1,  # Line shape
        Inches(0.5), Inches(1.1), Inches(9), Inches(0)
    )
    line.line.color.rgb = RGBColor(20, 40, 80)
    line.line.width = Pt(2)
    
    # Determine layout based on content
    has_image = "image" in slide_data and os.path.exists(slide_data.get("image", ""))
    has_grid = "image_grid" in slide_data
    
    if has_grid:
        # Image grid layout
        add_image_grid(slide, slide_data)
    elif has_image:
        # Split layout: bullets on left, image on right
        add_bullets(slide, slide_data["bullets"], Inches(0.5), Inches(1.5), Inches(4.5), Inches(5))
        slide.shapes.add_picture(slide_data["image"], Inches(5.5), Inches(1.5), width=Inches(4))
    else:
        # Full width bullets
        add_bullets(slide, slide_data["bullets"], Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    
    # Add notes
    if "notes" in slide_data:
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]

def add_bullets(slide, bullets, left, top, width, height):
    """Add bullet points to slide"""
    text_box = slide.shapes.add_textbox(left, top, width, height)
    text_frame = text_box.text_frame
    text_frame.word_wrap = True
    
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        
        p.text = bullet
        p.level = 0
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(40, 40, 40)
        p.space_before = Pt(12)
        p.space_after = Pt(6)

def add_image_grid(slide, slide_data):
    """Add a grid of images"""
    images = slide_data.get("image_grid", [])
    
    # 2x2 grid layout
    grid_positions = [
        (Inches(0.5), Inches(1.5)),
        (Inches(5.25), Inches(1.5)),
        (Inches(0.5), Inches(4)),
        (Inches(5.25), Inches(4))
    ]
    
    for i, img_path in enumerate(images[:4]):
        if os.path.exists(img_path):
            left, top = grid_positions[i]
            slide.shapes.add_picture(img_path, left, top, width=Inches(4))

def add_appendix_slide(prs, slide_data):
    """Add appendix slide with attachments"""
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = slide_data["title"]
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(20, 40, 80)
    
    # Add attachments list
    attachments = slide_data.get("attachments", [])
    y_pos = 1.5
    
    for attachment in attachments:
        if os.path.exists(attachment):
            # Add small thumbnail
            try:
                slide.shapes.add_picture(attachment, Inches(0.5), Inches(y_pos), width=Inches(2))
            except:
                pass
            
            # Add filename
            text_box = slide.shapes.add_textbox(Inches(3), Inches(y_pos), Inches(6), Inches(0.5))
            text_frame = text_box.text_frame
            text_frame.text = f"📎 {attachment}"
            text_frame.paragraphs[0].font.size = Pt(14)
            
            y_pos += 1.2
            
            if y_pos > 6:  # Start new column or slide if needed
                break
    
    # Add notes
    if "notes" in slide_data:
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]

def add_signoff_slide(prs, slide_data):
    """Add sign-off slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Add background color
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(240, 240, 240)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = slide_data["title"]
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(20, 40, 80)
    title_para.alignment = PP_ALIGN.CENTER
    
    # Add content
    content_box = slide.shapes.add_textbox(Inches(1.5), Inches(3.5), Inches(7), Inches(2))
    content_frame = content_box.text_frame
    for bullet in slide_data["bullets"]:
        p = content_frame.add_paragraph()
        p.text = bullet
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(40, 40, 40)
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(12)
    
    # Add signature lines
    sig_box = slide.shapes.add_textbox(Inches(2), Inches(5.5), Inches(6), Inches(1))
    sig_frame = sig_box.text_frame
    sig_frame.text = "\n\n_________________________\nSignature & Date"
    sig_para = sig_frame.paragraphs[0]
    sig_para.font.size = Pt(14)
    sig_para.alignment = PP_ALIGN.CENTER
    
    # Add notes
    if "notes" in slide_data:
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]

def generate_presentation():
    """Generate the complete presentation"""
    print("=" * 60)
    print("INCIDENT INVESTIGATION REPORT - Presentation Generator")
    print("=" * 60)
    
    # Create placeholder images
    print("\n[1/3] Creating placeholder images...")
    create_all_placeholders()
    
    # Create presentation
    print("\n[2/3] Generating PowerPoint presentation...")
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Process each slide
    for i, slide_data in enumerate(presentation_data["slides"], 1):
        print(f"  → Adding slide {i}/{len(presentation_data['slides'])}: {slide_data['title']}")
        
        if slide_data["id"] == 1:
            add_title_slide(prs, slide_data, presentation_data["metadata"])
        elif slide_data["id"] == 13:
            add_appendix_slide(prs, slide_data)
        elif slide_data["id"] == 14:
            add_signoff_slide(prs, slide_data)
        else:
            add_content_slide(prs, slide_data)
    
    # Save presentation
    output_file = "Incident_Investigation_Report.pptx"
    prs.save(output_file)
    
    print(f"\n[3/3] Presentation saved: {output_file}")
    print("\n" + "=" * 60)
    print("✓ PRESENTATION GENERATED SUCCESSFULLY")
    print("=" * 60)
    print(f"\nOutput file: {output_file}")
    print(f"Total slides: {len(presentation_data['slides'])}")
    print(f"Placeholder images: 7")
    print("\nFeatures included:")
    print("  ✓ Professional layouts with custom styling")
    print("  ✓ Image placeholders for all evidence photos")
    print("  ✓ Speaker notes in Arabic for each slide")
    print("  ✓ Bullet points with proper formatting")
    print("  ✓ Image grids for photo overview")
    print("  ✓ Appendix with full-size attachments")
    print("  ✓ Sign-off slide with signature area")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    generate_presentation()
