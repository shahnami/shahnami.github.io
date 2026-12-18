"""Generate the one-page portfolio CV with ReportLab. Run from the workspace root."""
from pathlib import Path
from argparse import ArgumentParser
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

parser = ArgumentParser(description=__doc__)
parser.add_argument('--fintech',action='store_true',help='Produce the financial infrastructure edition for applications.')
parser.add_argument('--output',type=Path)
args = parser.parse_args()
fintech = args.fintech
focus = 'Financial' if fintech else 'Blockchain'
pdf = args.output or Path('nami-shah-fintech.pdf' if fintech else 'public/nami-shah-cv.pdf')
pdf.parent.mkdir(parents=True, exist_ok=True)
fontdir = Path('/System/Library/Fonts/Supplemental')
regular, bold = 'Helvetica', 'Helvetica-Bold'
if (fontdir / 'Arial.ttf').exists():
    for name, file in [('NS', 'Arial.ttf'), ('NSBold', 'Arial Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name, str(fontdir / file)))
    regular, bold = 'NS', 'NSBold'
c = Canvas(str(pdf), pagesize=A4, pageCompression=1, invariant=1)
c.setAuthor('Nami Shah')
c.setTitle(f'Nami Shah - Development Manager | {focus} Infrastructure and Security')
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
put(f'Development Manager  |  {focus} Infrastructure & Security',font=bold,size=12,color=accent)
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
if fintech:
    line('Development Manager with 9+ years in cybersecurity and software development. Earned three promotions in four years at OpenZeppelin. Led delivery of institutional lending software and built controls for tokenised deposits.')
else:
    line('Development Manager with 9+ years in cybersecurity and software development. Earned three promotions in four years at OpenZeppelin and led delivery of financial infrastructure and open-source security tools.')
section('Experience')
end = put('OpenZeppelin',font=bold,size=11.2,color=ink)
put(' (now part of S&P Global Ratings)',end,size=10,color=grey)
y -= 16
group_indent = 11
def achievement(s,link=None):
    if link:
        label,url=link
        x=margin+group_indent+11+pdfmetrics.stringWidth(s[:s.index(label)],regular,10)
        end=x+pdfmetrics.stringWidth(label,regular,10)
        assert end < w-margin
        c.linkURL(url,(x,y-2,end,y+10),relative=0)
    line(s,True,size=10,after=3.5,indent=group_indent)
role('Development Manager','Jul 2025 - Present',indent=group_indent)
achievement('Led a team of up to three engineers across client projects. Directed architecture and delivery for an institutional lending platform, working with the client and smart contract engineers.')
role('Lead Developer','Jan 2024 - Jul 2025',indent=group_indent)
achievement('Led the design and development of OpenZeppelin Monitor, a multi-chain security platform built in Rust.',
            ('OpenZeppelin Monitor','https://github.com/OpenZeppelin/openzeppelin-monitor'))
role('Senior Developer','Jan 2022 - Jan 2024',indent=group_indent)
achievement('Built deployment workflows and approval controls for smart contracts in OpenZeppelin Defender.')
role('Full Stack Ethereum Developer','Jul 2021 - Jan 2022',indent=group_indent)
achievement('Developed transaction and monitoring features for Defender, including token transfers and the Sentinel API.')
role('Founder, Third Origin','Dec 2025 - Present')
line('Built independent products. Continued as Development Manager at OpenZeppelin on contract from January 2026.',True,after=4)
role('Security Consultant, MWR InfoSecurity / F-Secure','Mar 2019 - Jun 2021')
line('Led web, mobile and infrastructure security assessments and automated attack surface discovery.',True,after=4)
role('Co-Founder & Managing Director, App Maven (UK)','Jul 2019 - Jul 2023')
line('Led web and mobile projects for startups and managed client relationships and finances at a two-person firm.',True)
line('Earlier roles at Accenture and The Security Factory (2016-2017) covered security implementation and penetration testing.',size=9.4,color=grey)
section('Selected Projects')
project('OIF Solver', 'Designed a settlement engine for transfers across blockchains. Worked with the Ethereum Foundation on order fulfilment, duplicate payment checks and recovery after interruptions.' if fintech else
        'Designed and prototyped a cross-chain settlement engine and coordinated OpenZeppelin’s engineering work with the Ethereum Foundation.', 'https://github.com/openintentsframework/oif-solver')
project('Bitmine', 'Developed ledger reconciliation and monitoring for an open-source tokenised deposits platform. Added safeguards against duplicate credits and tested alerts for stalled processing.')
project('OpenZeppelin Relayer', 'Helped extend transaction delivery and wallet synchronisation to the Midnight network.', 'https://github.com/OpenZeppelin/openzeppelin-relayer')
project('SARA', 'Developed a hackathon-winning prototype that became Fluidkey’s official account recovery tool.', 'https://docs.fluidkey.com/readme/recovery/')
section('Technical Skills')
entry('Leadership','Engineering management, architecture, project estimation, scope negotiation, delivery planning')
entry('Languages','Rust, TypeScript, Python, SQL')
if fintech:
    entry('Financial systems','Institutional lending, tokenised deposits, ledger reconciliation, transaction monitoring')
else:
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
