"""Build the supplementary extraction sheet from the tables in main.tex and reference.bib.
Usage: python3 scripts/make_extraction_sheet.py main.tex reference.bib supplementary/extraction_sheet.xlsx"""
import re, sys, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

tex, bib, out = sys.argv[1:4]
t = pathlib.Path(tex).read_text(); b = pathlib.Path(bib).read_text()

def strip_rev(s):
    """Remove the \\rev{...} revision markup (purple text) and keep its content."""
    out = []; i = 0
    while True:
        j = s.find('\\rev{', i)
        if j < 0: out.append(s[i:]); break
        out.append(s[i:j]); k = j + 5; d = 1
        while d:
            d += (s[k] == '{') - (s[k] == '}'); k += 1
        out.append(strip_rev(s[j + 5:k - 1])); i = k
    return ''.join(out)

t = strip_rev(t.replace('\\newcommand{\\rev}[1]{\\textcolor{blue}{#1}}', ''))

def detex(s):
    s = s.replace(r"\times", "×").replace(r"\'a", "á").replace(r'\"o','ö').replace(r'\_','_').replace(r'\-','').replace(r'$_2$', '₂').replace(r'\sci{','{')
    s = re.sub(r'\\cite\{[^}]*\}', '', s)
    s = s.replace('\\hspace{0pt}', '').replace('~', ' ').replace('\\,', ' ').replace('\\%', '%').replace('\\&', '&')
    s = re.sub(r'\$\^\{\\ast\}\$', '*', s)
    s = re.sub(r'\$\^\{?(-?\d+)\}?\$', r'^\1', s)
    s = s.replace('\\(\\mu\\)', 'µ').replace('$\\mu$', 'µ').replace('\\(\\lambda\\)', 'λ').replace('$\\times$', '×').replace('\\(^{\\circ}\\)', '°')
    s = s.replace('$\\geq$', '≥').replace('$\\leq$', '≤').replace('$\\approx$', '≈').replace('$\\pm$', '±').replace('$<$', '<').replace('$>$', '>')
    s = re.sub(r'\\(emph|textit|textbf|mbox|sci)\{([^{}]*)\}', r'\2', s)
    s = s.replace('--', '–').replace('\\ldots', '…').replace('$', '').replace('{', '').replace('}', '').replace('\\', '')
    return re.sub(r'\s+', ' ', s).strip()

def rows(label):
    a = t.index('\\label{' + label + '}'); e = t.index('\\end{longtable}', a)
    out = []
    for r in t[a:e].split('\\\\'):
        r = r.split('\\endfoot')[-1].split('\\endhead')[-1].strip()
        r = re.sub(r'^\\(midrule|addlinespace(\[[^\]]*\])?|bottomrule)\s*', '', r).strip()
        if '&' in r and not r.startswith('\\caption') and 'toprule' not in r:
            out.append([c.strip() for c in r.split('&')])
    return out

def key(c): return re.search(r'\\cite\{([^}]*)\}', c).group(1)
def bibentry(k):
    i = b.index('{' + k + ','); j = b.index('\n}\n', i); e = b[i:j]
    typ = b[b.rfind('@', 0, i) + 1:i]
    def f(n):
        m = re.search(n + r'\s*=\s*\{(.*?)\},?\s*\n', e + '\n', re.S); return detex(m.group(1)) if m else ''
    au = f('author'); first = au.split(' and ')[0].split(',')[0]
    venue = f('journal') or f('booktitle') or f('howpublished') or f('note')
    kind = {'article': 'Journal article', 'inproceedings': 'Conference paper', 'misc': 'Preprint'}.get(typ, typ)
    if 'SSRN' in venue or 'arXiv' in venue: kind = 'Preprint'
    return first, f('year'), f('title'), venue, kind, f('doi')

ov = {key(r[0]): r for r in rows('tab:overview') if '\\cite{' in r[0]}
pf = {key(r[0]): r for r in rows('tab:performance') if '\\cite{' in r[0]}
cw = {key(r[0]): r for r in rows('tab:crops_weeds') if '\\cite{' in r[0]}
assert set(ov) == set(pf) == set(cw) and len(ov) == 44, (len(ov), len(pf), len(cw))

F = 'Arial'; thin = Side(style='thin', color='BBBBBB')
def style(ws, widths, nrows):
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    for c in ws[1]:
        c.font = Font(name=F, bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='2F5D50')
        c.alignment = Alignment(wrap_text=True, vertical='center')
    for r in ws.iter_rows(min_row=2, max_row=nrows):
        for c in r:
            c.font = Font(name=F, size=10); c.alignment = Alignment(wrap_text=True, vertical='top'); c.border = Border(bottom=thin)
    ws.freeze_panes = 'C2'; ws.auto_filter.ref = ws.dimensions

wb = Workbook(); ws = wb.active; ws.title = 'Studies'
ws.append(['No.', 'Citation key', 'First author', 'Year', 'Title', 'Venue', 'Publication type', 'DOI',
           'Detection module', 'Crop (overview table)', 'Laser type', 'Laser power or dose', 'Operating mode',
           'Perception metric', 'Targeting or treatment outcome', 'Crop or application context', 'Weed taxa or groups', 'Outcome class (Table 5)'])
for n, k in enumerate(ov, 1):
    fa, yr, ti, ve, kind, doi = bibentry(k); o = ov[k]; p = pf[k]; c = cw[k]
    ws.append([n, k, fa, int(yr) if yr.isdigit() else yr, ti, ve, kind, doi] + [detex(x) or '—' for x in o[1:6] + [p[2], p[3], c[1], c[2], p[4]]])
style(ws, [5, 24, 14, 7, 46, 30, 15, 26, 28, 16, 24, 24, 13, 40, 40, 20, 50, 18], ws.max_row)
last = ws.max_row

lr = wb.create_sheet('Laser regimes')
lr.append(['Weed (crop)', 'Laser', 'Power', 'Exposure', 'Nominal energy', 'Outcome', 'Source (citation keys)', 'Outcome type (Table 8)', 'Growth stage or size', 'Aim point', 'Spot diameter', 'Outcome assessment timing'])
for r in rows('tab:laser_params'):
    if len(r) >= 6 and 'Weed (crop)' not in r[0]:
        ks = '; '.join(sorted(set(sum([x.split(',') for x in re.findall(r'\\cite\{([^}]*)\}', ' '.join(r))], []))))
        stage = {'rakhmatulin2020concept':'35 days, shoots under 100 mm','czymmek2026field':'Cotyledon to four-leaf', 'andreasen2024couch':'Plants from one-node rhizome fragments','heisel2002laser': 'Stem diameter 1–1.8 mm', 'andreasen2024common': 'Cotyledon to four-leaf', 'coleman2021low': 'Three- and seven-leaf', 'walsh2025diode': 'Earliest and latest stages tested'}.get(ks)
        aim = {'malik2026delta':'Leaf emergence point','czymmek2026field':'Spiral across weed bounding box', 'rakhmatulin2020concept':'Stem','wane2026realworld':'Meristem','mwitta2024diode': 'Stem', 'heisel2001cutting': 'Stem below meristem'}.get(ks)
        spot = {'wang2025targeting':'2 mm (static cutting test)','andreasen2024common':'2 mm', 'andreasen2024couch':'2 mm','rakhmatulin2020concept':'0.80 mm at 5 W','mwitta2024diode':'Approx. 4 mm beam width','wane2026realworld':'5 mm beam width'}.get(ks)
        timing = {'qin2024veronica':'15 days','woltjen2008plant':'7 days after treatment','malik2026delta':'10 days after treatment','sosnoskie2025laser':'Season end','andreasen2024couch':'21 days after the second treatment','marx2012damage':'Fresh mass at two weeks','rakhmatulin2020concept':'Immediate stem cut','wane2026realworld':'Single field pass'}.get(ks)
        lr.append([detex(x) for x in r[:6]] + [ks, detex(r[6])] + [v or 'NR' for v in (stage, aim, spot, timing)])
style(lr, [30, 22, 14, 14, 16, 56, 30, 20, 30, 25, 22, 28], lr.max_row); lr.freeze_panes = 'B2'

sm = wb.create_sheet('Summary')
items = [('Studies in the core corpus', f'=COUNTA(Studies!B2:B{last})'),
         ('Journal articles', f'=COUNTIF(Studies!G2:G{last},"Journal article")'),
         ('Conference papers', f'=COUNTIF(Studies!G2:G{last},"Conference paper")'),
         ('Preprints', f'=COUNTIF(Studies!G2:G{last},"Preprint")'),
         ('Published 2024 or later', f'=COUNTIF(Studies!D2:D{last},">=2024")'),
         ('Perception metric unavailable (NR)', f'=COUNTIF(Studies!N2:N{last},"NR")'),
         ('Targeting or treatment outcome unavailable (NR)', f'=COUNTIF(Studies!O2:O{last},"NR")')]
rc = wb.create_sheet('Reporting')
rc.append(['No.', 'Citation key', 'Design', 'Detection method','Perception metric','Crop','Weed taxa or groups','Laser type','Power or energy','Operating mode','Outcome or timing','Items available','Applicable items'])
for r in list(ws.values)[1:]:
    num,k=r[:2]
    dose=r[8].startswith('None (dose')
    def usable(x):
        return int(x is not None and not str(x).startswith(('NR','None','–','—')))
    values=[usable(r[i]) for i in (8,13,9,16,10,11,12,14)]
    if dose: values[:3]=['N/A']*3
    if k=='malik2026delta': values[0]=1
    if k=='sixwheel': values[5]=0
    if k=='heisel2001cutting': values[5]=1
    rc.append([num,k,'Dose–response' if dose else 'System']+values+[values.count(1),5 if dose else 8])
rows_report=list(rc.values)[1:]
totals=[sum(r[i]==1 for r in rows_report) for i in range(3,11)]
assert totals==[32,28,30,32,29,27,28,36], totals
assert sum(r[4]==r[10]==1 for r in rows_report)==20
assert sum(r[11]==8 for r in rows_report)==9
assert sum(r[11]<=4 and r[12]==8 for r in rows_report)==13
assert sum(r[11]==r[12]==5 for r in rows_report)==6
style(rc,[6,27,19,14,14,12,15,13,14,14,14,13,13],rc.max_row)
rc.freeze_panes='D2'
for rw in list(rc.rows)[1:]:
    for c in rw[3:11]:
        c.fill=PatternFill('solid',fgColor={1:'DEF2E8',0:'FDEAE4','N/A':'EDEFF3'}[c.value])
        c.alignment=Alignment(horizontal='center',vertical='center')
items.extend([
  ('Studies with a perception metric','=SUM(Reporting!E2:E45)'),
  ('Studies with an outcome or timing result','=SUM(Reporting!K2:K45)'),
  ('Studies with both metrics','=SUMPRODUCT(Reporting!E2:E45,Reporting!K2:K45)'),
  ('Unclassified laser sources','=COUNTIF(Reporting!H2:H45,0)'),
  ('Studies with usable power or energy','=SUM(Reporting!I2:I45)'),
  ('Principal outcome of weeding or control','=COUNTIF(Studies!R2:R45,"W")'),
  ('Principal outcome of biomass reduction','=COUNTIF(Studies!R2:R45,"B")'),
  ('System studies with all eight items','=COUNTIF(Reporting!L2:L45,8)'),
  ('System studies with four or fewer items','=COUNTIFS(Reporting!L2:L45,"<=4",Reporting!M2:M45,8)'),
  ('Dose studies with all five items','=COUNTIFS(Reporting!L2:L45,5,Reporting!M2:M45,5)')])

sm.append(['Quantity', 'Value'])
for a_, f_ in items: sm.append([a_, f_])
sm.append([]); sm.append(['Definitions'])
for definition in [
    'The Reporting sheet uses 1 for available information, 0 for unavailable or ambiguous information, and N/A for an item that does not apply.',
    'Detection methods include automated detection and manual targeting. The power or energy category covers optical power, energy per target and line energy.',
    'NR indicates that a value was unavailable for comparison. An asterisk in the Studies sheet indicates two different ratings for the same laser.',
    'In the Laser regimes sheet, (r) denotes reported energy, (c) the nominal product of power and exposure time, and (m) a model estimate. The asterisk identifies an earlier dose–response experiment outside the sample of 44 studies.',
    'Outcome types follow Table 5. W denotes weeding or control, B biomass reduction, T targeting, D a dose or exposure threshold, I an immediate effect or timing measure, M a model estimate and P scheduling. A dash indicates no separate outcome.']:
    sm.append([definition])
sm.column_dimensions['A'].width = 60; sm.column_dimensions['B'].width = 12
for r in sm.iter_rows():
    for c in r: c.font = Font(name=F, size=10, bold=(c.row == 1 or c.value == 'Definitions')); c.alignment = Alignment(wrap_text=(c.column == 1), vertical='top')
for sheet in (ws,lr,sm,rc):
    for row in sheet:
        import textwrap
        height=max([len(textwrap.wrap(str(c.value),width=max(4,int(0.92*sheet.column_dimensions[c.column_letter].width)))) for c in row if c.value and c.data_type!='f'] or [1])
        sheet.row_dimensions[row[0].row].height=min(405,max(32,16*(height+1)))
for c in ws['H'][1:]:
    if c.value:
        c.hyperlink='https://doi.org/'+c.value
        c.font=Font(name=F,size=10,color='234E91',underline='single')
wb.save(out); print('rows', last - 1, 'regimes', lr.max_row - 1)
