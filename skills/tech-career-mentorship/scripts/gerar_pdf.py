#!/usr/bin/env python3
"""Render a mentoring report PDF from a JSON content file.

Usage:
    python3 gerar_pdf.py conteudo.json saida.pdf

Needs reportlab (pip install reportlab). The JSON holds the whole report, so
the next update only edits the JSON and renders it again. See
templates/exemplo-conteudo.json for every block type.

Inline markup allowed in any text: <b>bold</b>, <i>italic</i>, <br/> and
[label](https://url) for a clickable link. Escape a literal & as &amp;.
"""
import json
import re
import sys

from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (PageBreak, Paragraph,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

NAVY, TEAL = HexColor('#142B45'), HexColor('#087E8B')
INK, MUTED, LINE = HexColor('#243447'), HexColor('#5C6B78'), HexColor('#D7E0E6')
STRIPE, CALLOUT = HexColor('#F7F9FA'), HexColor('#EAF3F5')

REG, BOLD = 'Helvetica', 'Helvetica-Bold'
FONT_CANDIDATES = [
    ('/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf'),
    ('/Library/Fonts/Arial.ttf', '/Library/Fonts/Arial Bold.ttf'),
    ('C:/Windows/Fonts/arial.ttf', 'C:/Windows/Fonts/arialbd.ttf'),
    ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
]
for regular, bold in FONT_CANDIDATES:
    try:
        pdfmetrics.registerFont(TTFont('MSans', regular))
        pdfmetrics.registerFont(TTFont('MSans-B', bold))
        pdfmetrics.registerFontFamily('MSans', normal='MSans', bold='MSans-B', italic='MSans', boldItalic='MSans-B')
        REG, BOLD = 'MSans', 'MSans-B'
        break
    except Exception:
        pass


def style(name, size, leading, font=None, color=INK, **kw):
    return ParagraphStyle(name, fontName=font or REG, fontSize=size, leading=leading, textColor=color, **kw)


S = {
    'eyebrow': style('eyebrow', 7.2, 8.5, BOLD, TEAL, spaceAfter=3),
    'title': style('title', 20, 22, BOLD, NAVY, spaceAfter=4),
    'subtitle': style('subtitle', 8, 10, color=MUTED, spaceAfter=6),
    'heading': style('heading', 11.2, 13, BOLD, NAVY, spaceBefore=7, spaceAfter=4),
    'body': style('body', 8.5, 10.6, spaceAfter=2),
    'small': style('small', 8, 9.7, spaceAfter=1),
    'tiny': style('tiny', 7.2, 8.8, color=MUTED),
    'cell': style('cell', 8, 9.7),
    'cell_first': style('cell_first', 8, 9.7, BOLD, NAVY),
    'cell_links': style('cell_links', 7.8, 9.5),
    'head': style('head', 7.5, 9.1, BOLD, colors.white),
    'callout': style('callout', 8.5, 10.5),
}

LINK = re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)')


def markup(text):
    """Turn [label](url) into a clickable link; keep reportlab inline tags."""
    def repl(m):
        url = m.group(2).replace('&amp;', '&').replace('&', '&amp;')
        return f'<link href="{url}" color="#087E8B"><u>{m.group(1)}</u></link>'
    return LINK.sub(repl, text)


def para(text, kind='body'):
    return Paragraph(markup(text), S[kind])


def table(block, frame_width):
    headers, rows = block['headers'], block['rows']
    widths = block.get('widths')  # mm, should add up to the frame width (174)
    col_w = [w * mm for w in widths] if widths else [frame_width / len(headers)] * len(headers)
    link_cols = set(block.get('link_columns', []))
    data = [[para(h.upper(), 'head') for h in headers]]
    for row in rows:
        data.append([para(v, 'cell_first' if i == 0 else 'cell_links' if i in link_cols else 'cell')
                     for i, v in enumerate(row)])
    pad = block.get('padding', 3.5)
    t = Table(data, colWidths=col_w, repeatRows=1)
    t.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), .35, LINE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 3.5), ('RIGHTPADDING', (0, 0), (-1, -1), 3.5),
        ('TOPPADDING', (0, 0), (-1, -1), pad), ('BOTTOMPADDING', (0, 0), (-1, -1), pad),
        ('BACKGROUND', (0, 0), (-1, 0), NAVY),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, STRIPE]),
    ]))
    return t


def callout(block, frame_width):
    t = Table([[para(block['text'], 'callout')]], colWidths=[frame_width])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), CALLOUT),
                           ('LINEBEFORE', (0, 0), (0, -1), 2.2, TEAL),
                           ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                           ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4)]))
    return t


def build_story(content, frame_width):
    story = []
    for page_no, page in enumerate(content['pages']):
        if page_no:
            story.append(PageBreak())
        story += [para(page.get('eyebrow', ''), 'eyebrow'), para(page['title'], 'title')]
        if page.get('subtitle'):
            story.append(para(page['subtitle'], 'subtitle'))
        for block in page['blocks']:
            kind = block['type']
            if kind == 'heading':
                story.append(para(block['text'], 'heading'))
            elif kind in ('body', 'small', 'tiny'):
                story.append(para(block['text'], kind))
            elif kind == 'bullets':
                story += [para('• ' + item, block.get('size', 'small')) for item in block['items']]
            elif kind == 'table':
                story.append(table(block, frame_width))
            elif kind == 'callout':
                story.append(callout(block, frame_width))
            elif kind == 'spacer':
                story.append(Spacer(1, block.get('height', 4)))
            else:
                raise ValueError(f'unknown block type: {kind}')
    return story


def render(content, out_path):
    meta = content['meta']
    footer_left = meta['footer']
    margin = 18 * mm

    def page_frame(canvas, doc, total):
        w, h = A4
        canvas.saveState()
        canvas.setFillColor(NAVY)
        canvas.rect(0, h - 7 * mm, w, 7 * mm, fill=1, stroke=0)
        canvas.setFillColor(TEAL)
        canvas.rect(0, h - 7 * mm, 37 * mm, 1.2 * mm, fill=1, stroke=0)
        canvas.setFont(BOLD, 7.1)
        canvas.setFillColor(MUTED)
        canvas.drawString(margin, h - 14 * mm, meta.get('header', 'MENTORIA DE CARREIRA TECH'))
        canvas.setStrokeColor(LINE)
        canvas.line(margin, 13 * mm, w - margin, 13 * mm)
        canvas.setFont(REG, 6.8)
        canvas.drawString(margin, 8.5 * mm, footer_left)
        canvas.drawRightString(w - margin, 8.5 * mm, f'{doc.page} / {total}')
        canvas.restoreState()

    def make_doc():
        return SimpleDocTemplate(out_path, pagesize=A4, leftMargin=margin, rightMargin=margin,
                                 topMargin=19 * mm, bottomMargin=17 * mm,
                                 title=meta.get('title', 'Plano de desenvolvimento profissional'),
                                 author=meta.get('author', 'Mentoria de Carreira Tech'),
                                 subject=meta.get('subject', ''))

    # First pass counts the pages so the footer can say "n / total".
    probe = make_doc()
    probe.build(build_story(content, probe.width), onFirstPage=lambda c, d: None, onLaterPages=lambda c, d: None)
    total = probe.page
    doc = make_doc()
    frame = lambda c, d: page_frame(c, d, total)
    doc.build(build_story(content, doc.width), onFirstPage=frame, onLaterPages=frame)
    return total


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('usage: gerar_pdf.py conteudo.json saida.pdf')
    with open(sys.argv[1], encoding='utf-8') as fh:
        data = json.load(fh)
    pages = render(data, sys.argv[2])
    limit = data['meta'].get('max_pages')
    print(f'{sys.argv[2]}: {pages} page(s)')
    if limit and pages > limit:
        sys.exit(f'over the page budget: {pages} > {limit}')
