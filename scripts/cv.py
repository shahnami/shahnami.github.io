"""Generate the one-page portfolio CV with ReportLab. Run from the workspace root."""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

pdf = Path('public/nami-shah-cv.pdf')
pdf.parent.mkdir(parents=True, exist_ok=True)
fontdir = Path('/System/Library/Fonts/Supplemental')
regular, bold = 'Helvetica', 'Helvetica-Bold'
if (fontdir / 'Arial.ttf').exists():
    for name, file in [('NS', 'Arial.ttf'), ('NSBold', 'Arial Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name, str(fontdir / file)))
    regular, bold = 'NS', 'NSBold'
c = Canvas(str(pdf), pagesize=A4, pageCompression=1, invariant=1)
c.setAuthor('Nami Shah')
c.setTitle('Nami Shah - Engineering Leadership | Blockchain Infrastructure and Security')
w,h = A4
margin = 37
width = w - 2*margin
ink = '#101D31'
body = '#233046'
accent = '#1649A9'
grey = '#3C4F67'
y = h-53

def put(s, x=margin, font=regular, size=10, color=body, href=None):
    end = x + pdfmetrics.stringWidth(s, font, size)
    assert end <= w - margin + .1, s
    c.setFont(font, size)
    c.setFillColor(HexColor(color))
    c.drawString(x,y,s)
    if href:
        c.linkURL(href,(x,y-2,end,y+size),relative=0)
    return end

def section(s):
    global y
    y -= 7
    end = put(s,font=bold,size=12,color=accent)
    c.setStrokeColor(HexColor('#BDCBE1'))
    c.setLineWidth(.55)
    c.line(end+9,y+3,w-margin,y+3)
    y -= 17

date_size = 9.6
month_width = max(pdfmetrics.stringWidth(m + ' ', regular, date_size)
                  for m in 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())
date_width = month_width + pdfmetrics.stringWidth('0000', regular, date_size)
separator_width = pdfmetrics.stringWidth(' - ', regular, date_size)
end_x = w - margin - date_width
start_x = end_x - separator_width - date_width

def date_cell(text, value):
    if value == 'Present':
        text.textOut(value)
    else:
        month, year = value.split()
        # Pad the space after each month, keeping the range in one text object.
        text.textOut(month)
        text.setCharSpace(month_width - pdfmetrics.stringWidth(month+' ',regular,date_size))
        text.textOut(' ')
        text.setCharSpace(0)
        text.textOut(year)

def role(title,date,indent=0):
    global y
    end = put(title,margin+indent,font=bold,size=10.3 if indent else 10.7,color=ink)
    assert end + 8 < start_x
    start, finish = date.split(' - ')
    text = c.beginText(start_x,y)
    text.setFont(regular,date_size)
    text.setFillColor(HexColor(grey))
    date_cell(text, start)
    text.textOut(' - ')
    date_cell(text, finish)
    c.drawText(text)
    y -= 15

def line(s, bullet=False, size=10.1, after=2.5, color=body, indent=0):
    global y
    offset = indent + (11 if bullet else 0)
    if bullet: put('•',margin+indent+1,color=ink)
    for part in simpleSplit(s,regular,size,width-offset):
        put(part,margin+offset,size=size,color=color)
        y -= size*1.26
    y -= after

def entry(lead,text,href=None):
    global y
    x=put(lead,font=bold,size=9.9,color=ink,href=href)
    put('  '+text,x,size=9.9)
    y -= 15

def project(name, text, href=None):
    global y
    size = 9.9
    x = put(name, font=bold, size=size, color=ink, href=href)
    gap = pdfmetrics.stringWidth('  ', regular, size)
    first = simpleSplit(text, regular, size, w - margin - x - gap)[0]
    put('  ' + first, x, size=size)
    y -= 13
    rest = text[len(first):].strip()
    if rest:
        line(rest, size=size, after=0)
    y -= 3

put('Nami Shah',font=bold,size=27,color=ink)
y -= 20
put('Engineering Manager  |  Blockchain Infrastructure & Security',font=bold,size=12,color=accent)
y -= 17
contact = 'Dubai, UAE'
for label,url in [('cv@nami.sh','mailto:cv@nami.sh'),('nami.sh','https://nami.sh'),('github.com/shahnami','https://github.com/shahnami'),('linkedin.com/in/namis','https://linkedin.com/in/namis')]:
    contact += '   |   '
    x = margin + pdfmetrics.stringWidth(contact,regular,9.7)
    contact += label
    c.linkURL(url,(x,y-2,margin+pdfmetrics.stringWidth(contact,regular,9.7),y+9.7),relative=0)
put(contact,size=9.7)
y -= 17
section('Summary')
line('Engineering manager with 9+ years in cybersecurity and software development. Led the design and delivery of blockchain infrastructure for financial institutions and open-source projects at OpenZeppelin.')
section('Experience')
put('OpenZeppelin',font=bold,size=11.2,color=ink)
y -= 16
group_indent = 11
role('Development Manager','Jul 2025 - Present',indent=group_indent)
line('Led an engineering team through the design and delivery of an institutional lending platform in partnership with a financial institution and smart contract engineers.',True,indent=group_indent)
line('Optimised the platform’s blockchain data infrastructure, contributing to a 90% reduction in RPC costs.',True,indent=group_indent)
line('Led multiple projects, working directly with clients to define requirements and set delivery priorities.',True,after=5,indent=group_indent)
role('Lead Developer','Jan 2024 - Jul 2025',indent=group_indent)
role('Senior Developer','Jan 2022 - Jan 2024',indent=group_indent)
role('Full Stack Ethereum Developer','Jul 2021 - Jan 2022',indent=group_indent)
line('Developed core transaction infrastructure for OpenZeppelin Defender and helped extend Relayer’s multi-chain support to the Midnight network.',True,after=5,indent=group_indent)
role('Founder, Third Origin','Dec 2025 - Present')
line('Founded a studio for consumer apps and developer tools. Provided technical consulting to OpenZeppelin.',True,after=5)
role('Security Consultant, MWR InfoSecurity / F-Secure','Mar 2019 - Jun 2021')
line('Led web, mobile and infrastructure security assessments and automated external attack surface discovery and open-source intelligence gathering.',True,after=5)
role('Co-Founder & Managing Director, App Maven','Jul 2019 - Jul 2023')
line('Co-founded a software consultancy and led product delivery, client strategy and financial operations.',True)
line('Earlier roles at Accenture and The Security Factory (2016-2017) covered security implementation and penetration testing.',size=9.4,color=grey)
section('Selected Projects')
project('OpenZeppelin Monitor', 'Led the architecture and development of an open-source, multi-chain monitoring platform in Rust, enabling configurable threat detection and real-time alerting across blockchain networks.', 'https://github.com/OpenZeppelin/openzeppelin-monitor')
project('OIF Solver', 'Designed the initial architecture of a cross-chain settlement engine and coordinated OpenZeppelin’s engineering efforts with the Ethereum Foundation, addressing transaction reliability and recovery.', 'https://github.com/openintentsframework/oif-solver')
project('Institutional Lending Platform', 'Designed the platform architecture and translated the institution’s compliance policies into eligibility checks for each lending pool.')
project('Bitmine', 'Contributed to an open-source institutional tokenised deposits platform, developing infrastructure for ledger reconciliation, transaction integrity and operational monitoring.')
project('SARA', 'Developed a hackathon-winning prototype that became Fluidkey’s official account recovery tool.', 'https://docs.fluidkey.com/readme/recovery/')
section('Technical Skills')
entry('Languages','Rust, TypeScript, Python, SQL')
entry('Blockchain','Ethereum, EVM, Stellar, Solana, Midnight, smart contracts, event indexing, EIP-7683')
entry('Infrastructure','AWS (Lambda, ECS, KMS), Docker, Kubernetes, PostgreSQL, Redis, Argo CD, GitHub Actions')
entry('Security','Penetration testing, threat modelling, access control, identity and KYC')
section('Education')
entry('MSc Cybersecurity and Management','University of Warwick, Distinction (2017-2018)')
entry('BSc Applied Computer Science (Cybercrime)','University College Howest, First Class (2013-2016)')
section('Certifications')
entry('Harvard Business School Online','Management Essentials')
entry('CREST','Registered Penetration Tester (CRT) and Practitioner Security Analyst (CPSA)')
print('Bottom margin',y+15)
assert y+15>=28
c.showPage()
c.save()
