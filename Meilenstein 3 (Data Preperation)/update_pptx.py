#!/usr/bin/env python3
"""
Update M3_Folien_DataPreparation.pptx from 9 to 16 slides.
Run from the M3 directory.
"""
import os
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
PPTX = os.path.join(BASE, 'M3_Folien_DataPreparation.pptx')
IMGS = os.path.join(BASE, 'images')

C = {
    'bg':     RGBColor(0x0d, 0x22, 0x35),
    'card':   RGBColor(0x1c, 0x3f, 0x5b),
    'paper':  RGBColor(0xf4, 0xef, 0xe4),
    'ink':    RGBColor(0xee, 0xf3, 0xf2),
    'soft':   RGBColor(0x93, 0xb2, 0xc4),
    'accent': RGBColor(0x6f, 0xd6, 0xd9),
    'warm':   RGBColor(0xe0, 0x87, 0x5a),
}

prs = Presentation(PPTX)


# ── helpers ──────────────────────────────────────────────────────

def set_bg(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = C['bg']

def tb(slide, text, l, t, w, h, size=11, col=None, bold=False,
       align=None, font=None):
    col = col or C['ink']
    box = slide.shapes.add_textbox(l, t, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    if align:
        p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.color.rgb = col
    run.font.bold = bold
    if font:
        run.font.name = font
    return box

def img_frame(slide, img_name, l, t, w, h):
    rr = slide.shapes.add_shape(5, l, t, w, h)
    rr.fill.solid()
    rr.fill.fore_color.rgb = C['paper']
    rr.line.fill.background()
    path = os.path.join(IMGS, img_name)
    if os.path.exists(path):
        m = Emu(182880)
        slide.shapes.add_picture(path, l + m, t + m, w - 2 * m, h - 2 * m)
    return rr

def blank_slide(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    for ph in list(s.placeholders):
        ph._element.getparent().remove(ph._element)
    set_bg(s)
    return s

def header(slide, kicker, num, total=16):
    tb(slide, kicker, 502920, 320040, 8500000, 365760,
       size=10, col=C['soft'], font='JetBrains Mono')
    tb(slide, f'{num:02d} / {total}', 10515600, 320040, 1280160, 365760,
       size=10, col=C['accent'], align=PP_ALIGN.RIGHT, font='JetBrains Mono')

def title_line(slide, text):
    tb(slide, text, 502920, 777240, 10972800, 822960,
       size=26, col=C['ink'], bold=True)


# ── 6 Feature Engineering slides ─────────────────────────────────

FE_SLIDES = [
    (1, 'Hausalter', False,
     'house_age = sale_year − yr_built',
     'Ersetzt das absolute Baujahr durch eine zeitnahe Größe. '
     'Ein Algorithmus kann mit „Alter zum Verkaufszeitpunkt" rechnen — '
     'mit einer Jahreszahl wie 1985 nicht.\n\nSkew: 0.47 — symmetrisch.',
     '[H2 — Wohnfläche als Wertindikator]  [H3 — Bauqualität]',
     'feat_house_age.png'),
    (2, 'Renovierungs-Flag', False,
     'was_renovated = (yr_renovated > 0)',
     'Der Rohwert yr_renovated enthält Platzhalterwert 0 für nicht renovierte '
     'Häuser. Ein binäres Flag (0/1) macht den Sachverhalt explizit nutzbar.\n\n'
     'Nur 910 von 21.436 Häusern renoviert (≈ 4 %).',
     '[Datenqualität — Platzhalterwert-Behandlung]',
     'feat_was_renovated.png'),
    (3, 'Preis pro Quadratfuß', True,
     'price_per_sqft = price / sqft_living',
     'Quotient aus zwei Merkmalen — macht Häuser unterschiedlicher Größe '
     'vergleichbar. Skew 1.25: moderat rechtsschief, Kandidat für '
     'Log-Transformation.',
     '[H1 — Preissegmentierung]  [H2 — Wohnfläche]',
     'feat_price_per_sqft.png'),
    (4, 'Verkaufszeitpunkt (= 3 Spalten)', False,
     'sale_year  ·  sale_month  ·  sale_season',
     'Aus dem Verkaufsdatum werden drei Spalten extrahiert, um Saisonalität '
     'sichtbar zu machen.\n\n'
     'Frühling am stärksten: 6.499  —  Winter am schwächsten: 3.679.',
     '[explorativ]',
     'feat_sale_time.png'),
    (5, 'Preissegment', True,
     'price_segment in {budget · mid · premium · luxury}',
     'Preis-Quartile → vier gleich große Gruppen, je ca. 5.360 Häuser. '
     'Macht H1 direkt testbar: Gibt es systematische Unterschiede in '
     'Wohnfläche und Bauqualität zwischen den Segmenten?',
     '[H1 — Preissegmentierung]  [H2 — Wohnfläche]',
     'feat_price_segment.png'),
    (6, 'Postleitzahl — Ausblick', False,
     'zipcode → Referential Attribute',
     '70 verschiedene Postleitzahlen in King County. Direkte Kodierung würde '
     '70 Dummy-Variablen erzeugen — zu viel Rauschen.\n\n'
     'Mögliche Anreicherung: Medianeinkommen / Schulbezirk via externem '
     'Datensatz. Bewusst zurückgestellt auf den Modeling-Meilenstein.',
     '[Ausblick — Modeling-Meilenstein 07.07.26]',
     None),
]

print('Creating Feature Engineering slides...')
for (num, title, highlight, formula, desc, tags, img) in FE_SLIDES:
    slide_num = 4 + num  # 5–10
    s = blank_slide(prs)
    header(s, f'FOLIE {slide_num:02d} — FEATURE ENGINEERING · {num} / 6', slide_num)
    title_line(s, f'Merkmal {num}: {title}')

    # Left: card background
    L, T, W, H = 502920, 1783080, 5349240, 3800000
    card = s.shapes.add_shape(5, L, T, W, H)
    card.fill.solid()
    card.fill.fore_color.rgb = C['card']
    if highlight:
        card.line.color.rgb = C['warm']
        card.line.width = Pt(1.0)
    else:
        card.line.fill.background()

    # Formula
    tb(s, formula, L + Emu(180000), T + Emu(150000), W - Emu(360000), Emu(380000),
       size=11, col=C['accent'], font='JetBrains Mono')
    # Feature title (inside card)
    tb(s, title, L + Emu(180000), T + Emu(580000), W - Emu(360000), Emu(430000),
       size=16, col=C['ink'], bold=True)
    # Description
    tb(s, desc, L + Emu(180000), T + Emu(1060000), W - Emu(360000), Emu(2200000),
       size=11, col=C['soft'])
    # Hypothesis tags
    tb(s, tags, L + Emu(180000), T + Emu(3350000), W - Emu(360000), Emu(350000),
       size=9, col=C['accent'], font='JetBrains Mono')

    # Right: image (or empty for Postleitzahl)
    if img:
        img_frame(s, img, 6263640, 1783080, 5486400, 3800000)
        caption = img.replace('feat_', '').replace('.png', '').replace('_', ' ')
        tb(s, caption + ' — Verteilung', 6263640, 5620000, 5486400, 274320,
           size=9, col=C['soft'], align=PP_ALIGN.CENTER, font='JetBrains Mono')

    print(f'  Folie {slide_num}: {title}')


# ── 2 Transformation detail slides ───────────────────────────────

TRANS_DETAIL = [
    (12, 'FOLIE 12 — TRANSFORMATION · HAUSALTER',
     'Hausalter: Verteilung vor und nach Log-Transformation',
     'feat_house_age.png',        'Vorher — house_age (raw) · rechtsschief',
     'transform_house_age_log.png', 'Nachher — log10(house_age) · Schiefe reduziert'),
    (13, 'FOLIE 13 — TRANSFORMATION · PREIS/QUADRATFUSS',
     'Preis/Quadratfuß: Verteilung vor und nach Log-Transformation',
     'feat_price_per_sqft.png',         'Vorher — price_per_sqft (raw) · Skew 1.25',
     'transform_price_per_sqft_log.png', 'Nachher — log10(price_per_sqft) · Schiefe reduziert'),
]

print('\nCreating Transformation detail slides...')
for (num, kicker, title, img_l, cap_l, img_r, cap_r) in TRANS_DETAIL:
    s = blank_slide(prs)
    header(s, kicker, num)
    title_line(s, title)

    # Left chart (before)
    img_frame(s, img_l, 502920, 1783080, 5486400, 3900000)
    tb(s, cap_l, 502920, 5730000, 5486400, 300000,
       size=9, col=C['soft'], align=PP_ALIGN.CENTER, font='JetBrains Mono')

    # Right chart (after)
    img_frame(s, img_r, 6263640, 1783080, 5486400, 3900000)
    tb(s, cap_r, 6263640, 5730000, 5486400, 300000,
       size=9, col=C['soft'], align=PP_ALIGN.CENTER, font='JetBrains Mono')

    print(f'  Folie {num}')


# ── Delete old combined Feature Engineering slide (index 4) ──────

print('\nDeleting old Feature Engineering slide...')
xml_slides = prs.slides._sldIdLst
sld_list = list(xml_slides)
sld_elem = sld_list[4]
r_id = sld_elem.get(qn('r:id'))
xml_slides.remove(sld_elem)
prs.part.drop_rel(r_id)
print(f'  Removed slide at index 4 (rId={r_id})')


# ── Reorder to final structure ────────────────────────────────────
# After deletion the indices are:
#  0-3  : Titel, TOC, Fahrplan, Bestandsaufnahme
#  4    : Transformation (old slide 6)
#  5    : Re-EDA         (old slide 7)
#  6    : Readiness      (old slide 8)
#  7    : Schluss        (old slide 9)
#  8-13 : 6 new FE slides
#  14-15: 2 new Transformation detail slides
#
# Desired order: 0,1,2,3, 8,9,10,11,12,13, 4, 14,15, 5,6,7

print('\nReordering slides...')
desired = [0, 1, 2, 3, 8, 9, 10, 11, 12, 13, 4, 14, 15, 5, 6, 7]
xml_slides = prs.slides._sldIdLst
current = list(xml_slides)
for s in current:
    xml_slides.remove(s)
for idx in desired:
    xml_slides.append(current[idx])
print(f'  Total slides: {len(prs.slides)}')


# ── Update numbering on untouched slides ─────────────────────────

REPLACEMENTS = {
    # slide index (after reorder) : {find: replace}
    1:  {'02 / 09': '02 / 16',
         '→ Folie 06': '→ Folie 11',
         '→ Folie 07': '→ Folie 14',
         '→ Folie 08': '→ Folie 15'},
    2:  {'03 / 09': '03 / 16'},
    3:  {'04 / 09': '04 / 16'},
    10: {'FOLIE 06 — TRANSFORMATION': 'FOLIE 11 — TRANSFORMATION',
         '06 / 09': '11 / 16'},
    13: {'FOLIE 07 — RE-EDA': 'FOLIE 14 — RE-EDA',
         '07 / 09': '14 / 16'},
    14: {'FOLIE 08 — READINESS-CHECK': 'FOLIE 15 — READINESS-CHECK',
         '08 / 09': '15 / 16'},
    15: {'09 / 09': '16 / 16'},
}

print('\nUpdating slide numbering...')
for slide_idx, reps in REPLACEMENTS.items():
    if slide_idx >= len(prs.slides):
        print(f'  WARNING: slide {slide_idx} out of range')
        continue
    slide = prs.slides[slide_idx]
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
        for para in shape.text_frame.paragraphs:
            full = ''.join(r.text for r in para.runs)
            for old, new in reps.items():
                if old in full:
                    # Replace in-place across runs
                    for run in para.runs:
                        if old in run.text:
                            run.text = run.text.replace(old, new)
                            print(f'  slide {slide_idx}: "{old}" → "{new}"')
                            break

# ── Save ─────────────────────────────────────────────────────────

prs.save(PPTX)
print(f'\n✓ Saved: {PPTX}')
print(f'  Total slides: {len(prs.slides)}')
