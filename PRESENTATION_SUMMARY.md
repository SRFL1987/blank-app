# Incident Investigation Report - Presentation Summary

## 📊 Generated Files

### Main Deliverable
- **Incident_Investigation_Report.pptx** (76 KB)
  - 14 professional slides
  - Full speaker notes in Arabic
  - Custom layouts and styling
  - Image placeholders integrated

### Placeholder Images (7 files)
1. **cover_photo.jpg** - Incident scene overview
2. **closeup_manhole.jpg** - Manhole damage detail
3. **tank_side.jpg** - Tank structural damage
4. **cabin_view.jpg** - Driver cabin area
5. **leakage_pattern.jpg** - Spill pattern evidence
6. **skid_marks.jpg** - Road evidence
7. **timeline_diagram.png** - Incident chronology

---

## 📑 Slide-by-Slide Breakdown

### Slide 1: Title Slide
**Layout:** Custom dark blue background with centered text
- **Title:** INCIDENT INVESTIGATION REPORT
- **Subtitle:** Tanker Rollover & Manhole Failure — [تاريخ] — [الموقع]
- **Metadata:** Vehicle: Scania 113H | Load: 18,000 L / 22,000 L (≈82%)
- **Image:** Cover photo placeholder
- **Speaker Notes:** Opening remarks and presentation objectives (Arabic)

### Slide 2: Executive Summary
**Layout:** Title + bullet points
- Scania 113H tanker rollover with 18,000L spill
- Structural tank damage and manhole cover separation
- No human injuries (adjust as needed)
- **Speaker Notes:** Brief results and importance of recommendations

### Slide 3: Incident Chronology
**Layout:** Split (bullets left, timeline diagram right)
- Normal operation → sudden maneuver/braking
- Liquid sloshing → raised center of gravity
- Tilt and rollover → sliding → cover separation
- **Image:** Timeline diagram
- **Speaker Notes:** Explain each point with photo evidence

### Slide 4: Site Photos Overview
**Layout:** 2×2 image grid
- **Grid Images:**
  1. Tank side view
  2. Cabin view
  3. Leakage pattern
  4. Skid marks
- **Speaker Notes:** Point out main damage areas

### Slide 5: Physical Evidence
**Layout:** Split (bullets left, close-up image right)
- Rust and corrosion around openings
- Torn manhole edges
- Clear sliding tracks and friction marks
- **Image:** Manhole close-up
- **Speaker Notes:** Explain how evidence links to each cause

### Slide 6: Why Manholes Failed
**Layout:** Title + bullet points
- Momentary internal pressure from sloshing
- Direct ground impact on openings during rollover
- Metal weakness/corrosion around edges
- **Speaker Notes:** Use simple diagram to show liquid force on cover

### Slide 7: Root Causes
**Layout:** Title + bullet points
- **Primary:** Sloshing due to partial fill (≈82%)
- **Secondary:** Structural weakness (corrosion + loose fasteners)
- **Immediate:** Sudden maneuver/hard braking or wheel departure
- **Speaker Notes:** Mention probability percentages for each cause

### Slide 8: Contributing Factors
**Layout:** Title + bullet points
- Night driving (reduced visibility)
- Sandy shoulder contributed to loss of control
- Lack of driver training on liquid tankers
- **Speaker Notes:** Provide practical example

### Slide 9: Environmental Impact & Immediate Actions
**Layout:** Title + bullet points
- Soil contamination — recommend removing 20–30 cm contaminated soil
- Immediate safety measures: isolation, spark prevention, tank emptying
- **Speaker Notes:** Mention environmental cleanup companies or general emergency procedures

### Slide 10: Corrective & Preventive Actions (CAPA)
**Layout:** Title + bullet points
- **Immediate:** Secure, empty, inspect tires and brakes
- **Short-term:** Replace covers, UT thickness test, repair baffles
- **Long-term:** Install manhole guards, maintenance programs, driver training
- **Speaker Notes:** Add implementation timeline (0–7, 7–30, 30–90 days)

### Slide 11: HSE Checklist
**Layout:** Title + bullet points
- Inspect covers before trip
- Verify intact baffles
- Record load level vs. capacity
- Driver signature on checklist
- **Speaker Notes:** Include small printable form template

### Slide 12: Recommendations & Conclusion
**Layout:** Title + bullet points
- Prevent operation of corroded tankers
- Adopt special speed limit (≤60 km/h) for loaded tankers
- Training program to reduce sloshing incidents
- **Speaker Notes:** Request approval for implementation and 30-day review

### Slide 13: Appendix — Photos (Full Size)
**Layout:** Vertical list with thumbnails
- All 6 evidence photos with captions
- High-resolution attachment references
- **Speaker Notes:** Ensure each photo is labeled with capture date

### Slide 14: Sign-off
**Layout:** Centered text with signature area
- Prepared by: [اسم المحقق] — Position — Contact
- Signature line and date field
- **Speaker Notes:** Request safety manager signature and organization seal

---

## 🎨 Design Features

### Color Scheme
- **Primary:** Dark blue (RGB 20, 40, 80) - Professional and authoritative
- **Background:** White/Light gray for readability
- **Text:** Dark gray (RGB 40, 40, 40) for body text
- **Accents:** Light gray for metadata and secondary info

### Typography
- **Title slides:** 36pt bold
- **Slide titles:** 32pt bold
- **Body text:** 18pt regular
- **Metadata:** 14pt regular

### Layout Principles
- Consistent margins (0.5" from edges)
- Clear visual hierarchy
- Balanced text-to-image ratio
- Professional spacing and alignment

---

## 📝 Speaker Notes (Arabic)

All slides include comprehensive speaker notes in Arabic to guide the presenter:
- Opening remarks and objectives
- Key points to emphasize
- Evidence connections
- Practical examples
- Implementation timelines
- Approval requests

---

## 🔄 Customization Instructions

### To Replace Placeholder Images:
1. Replace the .jpg/.png files with actual incident photos
2. Keep the same filenames OR update the script
3. Recommended resolution: 1920×1080 or higher
4. Re-run: `python generate_presentation.py`

### To Modify Content:
1. Edit the `presentation_data` dictionary in `generate_presentation.py`
2. Update slide titles, bullets, or notes
3. Re-run the script to regenerate

### To Add Slides:
1. Add new slide data to the `slides` array
2. Specify layout type (content, grid, appendix, etc.)
3. Re-run the script

---

## 📦 Technical Details

### Dependencies
- **python-pptx** (1.0.2) - PowerPoint generation
- **Pillow** (11.3.0) - Image processing
- **Python** 3.9+

### File Structure
```
/vercel/sandbox/
├── Incident_Investigation_Report.pptx  ← Main deliverable
├── generate_presentation.py            ← Generator script
├── cover_photo.jpg                     ← Placeholder images
├── closeup_manhole.jpg
├── tank_side.jpg
├── cabin_view.jpg
├── leakage_pattern.jpg
├── skid_marks.jpg
└── timeline_diagram.png
```

### Presentation Specifications
- **Format:** PowerPoint (.pptx)
- **Dimensions:** 10" × 7.5" (standard widescreen)
- **Total slides:** 14
- **File size:** ~76 KB (with placeholders)
- **Compatibility:** PowerPoint 2010+, Google Slides, LibreOffice Impress

---

## ✅ Quality Checklist

- [x] All 14 slides generated successfully
- [x] Speaker notes in Arabic on every slide
- [x] Image placeholders created and integrated
- [x] Professional styling and layout
- [x] Consistent formatting throughout
- [x] Bullet points properly formatted
- [x] Image grids for photo overview
- [x] Appendix with full-size references
- [x] Sign-off slide with signature area
- [x] Metadata included on title slide

---

## 🚀 Usage

### View the Presentation
```bash
# Open with PowerPoint, Google Slides, or LibreOffice
open Incident_Investigation_Report.pptx
```

### Regenerate with Custom Images
```bash
# Replace placeholder images with actual photos
# Then regenerate:
python generate_presentation.py
```

### Export to PDF
```bash
# Using LibreOffice (if available)
libreoffice --headless --convert-to pdf Incident_Investigation_Report.pptx
```

---

## 📧 Support

For modifications or questions about the presentation:
1. Review the `generate_presentation.py` script
2. Modify the `presentation_data` dictionary
3. Re-run the generator script
4. All changes will be reflected in the new .pptx file

---

**Generated:** December 7, 2025  
**Script Version:** 1.0  
**Format:** PowerPoint 2010+ (.pptx)
