from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether

out = 'resume/alexander-scott-resume.pdf'
doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=47, rightMargin=47,
                        topMargin=39, bottomMargin=35, title='Alexander Scott Resume',
                        author='Alexander Scott')
maroon = colors.HexColor('#6d1c1c')
ink = colors.HexColor('#222222')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='NameCustom', fontName='Helvetica-Bold', fontSize=19,
                          leading=22, textColor=maroon, alignment=TA_CENTER, spaceAfter=4))
styles.add(ParagraphStyle(name='ContactCustom', fontName='Helvetica', fontSize=8.5,
                          leading=11, alignment=TA_CENTER, spaceAfter=11))
styles.add(ParagraphStyle(name='HeadCustom', fontName='Helvetica-Bold', fontSize=9.5,
                          leading=12, textColor=maroon, spaceBefore=10, spaceAfter=4))
styles.add(ParagraphStyle(name='BodyCustom', fontName='Helvetica', fontSize=8.7,
                          leading=12, textColor=ink, spaceAfter=3))
styles.add(ParagraphStyle(name='EntryCustom', fontName='Helvetica-Bold', fontSize=8.8,
                          leading=12, textColor=ink, spaceBefore=4, spaceAfter=2))
story = []

def p(text, style='BodyCustom'):
    story.append(Paragraph(text, styles[style]))

def head(text):
    p(text.upper(), 'HeadCustom')

p('ALEXANDER SCOTT', 'NameCustom')
p('Charleston, SC | AlexEScott00@gmail.com | (309) 370-8891<br/>linkedin.com/in/alexescott | a-scott-17.github.io/website-resume/', 'ContactCustom')
head('Profile')
p('Marine Corps veteran and Sergeant (E-5) with five years of experience in physical security, personnel leadership, and operational accountability. Computer Information Systems student at the College of Charleston developing practical skills through coursework, client websites, and personal technology projects. Interested in IT, cybersecurity, technical security, and information systems roles.')
head('Professional experience')
p('UNITED STATES MARINE CORPS | Sergeant (E-5) | July 2019 - July 2024', 'EntryCustom')
p('Led and trained Marines while maintaining personnel, equipment, and readiness accountability in demanding operational settings.')
p('White House Communications Agency | Security and section leadership | January 2020 - December 2022', 'EntryCustom')
p('Supported security for communications missions serving Presidential and Vice-Presidential operations. Progressed through team, squad, and section leadership; coordinated with federal partners and maintained security procedures and accountability.')
p('1st Battalion, 1st Marines | Team leader and assistant NCOIC | 2023 - 2024', 'EntryCustom')
p('Supported team leadership and coordination of personnel, equipment, and readiness in an infantry unit.')
p('Marine Barracks Washington | Security and team leadership', 'EntryCustom')
p('Provided physical security supporting senior Department of Defense leadership and advanced to team leader.')
head('Selected technical work')
p('CLIENT WEBSITES | Titan Brazilian Jiu-Jitsu and Cooper Counseling', 'EntryCustom')
p('Built and maintained responsive sites for local organizations. Worked on content, forms, hosting, domains, DNS, HTTPS, and post-launch revisions.')
p('BMO HOME COMPANION | Active local prototype', 'EntryCustom')
p('Local web companion for household planning with a Python backend, authenticated HTTPS, timers, lists, and optional AI mode. Physical smart-home integrations remain untested.')
p('FACIAL EXPRESSION CLASSIFIER | Learning project', 'EntryCustom')
p('Used Python, OpenCV, and TensorFlow/Keras to display face and classifier labels from a local webcam feed. Labels are experimental and do not determine intent or risk.')
head('Education')
p('COLLEGE OF CHARLESTON | B.S. Computer Information Systems | Expected May 2028', 'EntryCustom')
p('Minors in Computer Science and Applied AI. CIS GPA: 3.386. Completed coursework includes Applied AI, Computer Programming I and II, Website Design, User Interface Development, Entrepreneurship Theory and Practice, and Managerial Accounting. Upcoming Spring 2027: Database Concepts and Website Programming.')
head('Skills and recognition')
p('Web: HTML, CSS, JavaScript, Git, GitHub Pages, Netlify, DNS, HTTPS. Programming: Python, Java. Security and leadership: physical security procedures, personnel accountability, training, and briefings.')
p('Microsoft Office Specialist: Excel (MO-200). Presidential Support Badge; Marine Corps Good Conduct Award; Letter of Appreciation. Previously granted TS/SCI clearance; current status not verified.')
doc.build(story)
print(out)
