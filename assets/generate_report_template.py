"""Generate the course-project explanatory-note (пояснювальна записка) template.

Produces explanatory-note-template.docx: a fillable Word document
pre-configured to ДСТУ 3008:2015's formatting requirements (verified against
the primary standard text — see lesson 5.7's External links):

- Times New Roman, 14pt, black, upright, 1.5 line spacing (clause 7.1.5)
- A4, margins: top/bottom >= 20mm, left >= 25mm, right >= 10mm (clause 7.1.11)
- First-line (paragraph) indent equal to five characters, ~1.25cm (clause 7.1.22)
- Structural-element / chapter headings: bold, uppercase, centered, no
  trailing period (clause 7.1.20)
- Page numbers: top-right corner, no trailing period; the title page counts
  in the numbering but shows no printed number (clauses 7.3.1, 7.3.3)

Structural elements included (clause 7.1.18 lists which are mandatory;
"Список авторів" and "Скорочення..." are dropped here since a single-author
student report normally doesn't need them, and "Передмова" is optional
per clause 4.6):
Титульний аркуш -> Реферат -> Зміст -> Вступ -> Розділ 1/2/3 -> Висновки ->
Декларація про використання засобів ШІ -> Список використаних джерел ->
Додатки.

The AI-use declaration isn't a ДСТУ 3008:2015 structural element -- it's a
course-specific addition required by Law of Ukraine "Про академічну
доброчесність" (No. 4742-IX, 2026), which treats undisclosed AI-generated
content as an academic integrity violation on par with plagiarism. See
course-project/brief.md's "AI Use & Disclosure" section for the policy this
implements.

The three body chapters map directly onto rubric.md's ТО / ТР / АРВ scoring
criteria — see course-project/rubric.md.

Regenerate with: python3 generate_report_template.py
(requires python-docx: pip install python-docx)
"""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Mm, Pt, Cm

FONT_NAME = "Times New Roman"
FONT_SIZE = Pt(14)
LINE_SPACING = 1.5
FIRST_LINE_INDENT = Cm(1.25)  # "five characters" per clause 7.1.22

doc = Document()

# --- base page geometry (clause 7.1.6, 7.1.11) -----------------------------
section = doc.sections[0]
section.page_height = Mm(297)
section.page_width = Mm(210)
section.top_margin = Mm(20)
section.bottom_margin = Mm(20)
section.left_margin = Mm(25)
section.right_margin = Mm(10)
section.header_distance = Mm(12.5)
section.footer_distance = Mm(12.5)

# --- base styles -------------------------------------------------------------
normal = doc.styles["Normal"]
normal.font.name = FONT_NAME
normal.font.size = FONT_SIZE
normal.font.color.rgb = None  # leave default (black)
rpr = normal.element.get_or_add_rPr()
rfonts = rpr.find(qn("w:rFonts"))
if rfonts is None:
    rfonts = OxmlElement("w:rFonts")
    rpr.append(rfonts)
rfonts.set(qn("w:eastAsia"), FONT_NAME)

pf = normal.paragraph_format
pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
pf.line_spacing = LINE_SPACING
pf.first_line_indent = FIRST_LINE_INDENT
pf.space_after = Pt(0)


def add_page_number_field(paragraph):
    """Insert a PAGE field (top-right header) — clause 7.3.1."""
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)


def heading(text, level=1, page_break_before=True):
    """A structural-element / chapter heading: bold, uppercase, centered,
    no trailing period (clause 7.1.20)."""
    p = doc.add_paragraph()
    if page_break_before:
        p.paragraph_format.page_break_before = True
    p.paragraph_format.first_line_indent = Cm(0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run(text.upper().rstrip("."))
    run.bold = True
    run.font.name = FONT_NAME
    run.font.size = FONT_SIZE
    return p


def subheading(text):
    """A subdivision heading: from a capital letter, paragraph indent, no
    trailing period (clause 7.1.21)."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text.rstrip("."))
    run.bold = True
    run.font.name = FONT_NAME
    run.font.size = FONT_SIZE
    return p


def body(text, italic=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.italic = italic
    run.font.name = FONT_NAME
    run.font.size = FONT_SIZE
    return p


def placeholder(text):
    """A bracketed fill-in prompt, shown in a distinct (non-printing-guide)
    style so a student can find every spot that still needs real content."""
    p = doc.add_paragraph()
    run = p.add_run(f"[{text}]")
    run.font.name = FONT_NAME
    run.font.size = FONT_SIZE
    run.font.color.rgb = None
    run.italic = True
    return p


# =============================================================================
# ТИТУЛЬНИЙ АРКУШ (title page) — clause 4.1, no printed page number (7.3.3)
# =============================================================================
p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("[Повна назва закладу вищої освіти]\n[Назва факультету / кафедри]")
r.font.name = FONT_NAME
r.font.size = FONT_SIZE

for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("КУРСОВА РОБОТА")
r.bold = True
r.font.size = Pt(18)
r.font.name = FONT_NAME

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("з дисципліни «Методи та системи штучного інтелекту»")
r.font.name = FONT_NAME
r.font.size = FONT_SIZE

for _ in range(2):
    doc.add_paragraph()

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("на тему: «[повна назва теми з course-project/themes.md,\nабо власна тема, погоджена з викладачем]»")
r.bold = True
r.font.name = FONT_NAME
r.font.size = FONT_SIZE

for _ in range(6):
    doc.add_paragraph()

for line in [
    "Виконав(-ла): здобувач [група]",
    "[Прізвище, ім'я, по батькові]",
    "",
    "Керівник: [посада, звання]",
    "[Прізвище, ім'я, по батькові]",
]:
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.right_indent = Cm(2)
    r = p.add_run(line)
    r.font.name = FONT_NAME
    r.font.size = FONT_SIZE

for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("[Місто] — [рік]")
r.font.name = FONT_NAME
r.font.size = FONT_SIZE

# =============================================================================
# РЕФЕРАТ (abstract) — clause 4.3, recommended on one page (4.3.5)
# =============================================================================
heading("Реферат")
body(
    "Пояснювальна записка: [кількість] с., [кількість] рис., "
    "[кількість] табл., [кількість] джерел, [кількість] додатків."
)
body(
    "Об'єкт дослідження: [те, що досліджується — процес, явище, задача]."
)
body("Предмет дослідження: [конкретний аспект об'єкта, що вивчається]. ")
body(
    "Мета роботи: [одне речення — див. Розділ 5.1, формулювання мети "
    "проєкту]."
)
body(
    "У роботі [коротко: який метод ШІ застосовано, яке технічне рішення "
    "реалізовано, з якою базовою лінією (baseline) виконано порівняння, "
    "який результат отримано]."
)
placeholder(
    "КЛЮЧОВІ СЛОВА: [5-7 слів/словосполучень великими літерами через кому — "
    "назва методу, предметної області, baseline тощо]"
)

# =============================================================================
# ЗМІСТ (table of contents) — clause 4.4
# =============================================================================
heading("Зміст")
body(
    "Замініть цей текст оновленим полем змісту (References → Table of "
    "Contents) після завершення форматування розділів нижче — сторінки "
    "нумеровані заголовки цього шаблону вже підготовлені для автозбирання "
    "змісту."
)
toc_entries = [
    ("Вступ", ""),
    ("Розділ 1. Теоретичне обґрунтування обраного методу", ""),
    ("Розділ 2. Опис технічного рішення та отриманих результатів", ""),
    ("Розділ 3. Порівняння з базовою лінією та аналіз результатів", ""),
    ("Висновки", ""),
    ("Декларація про використання засобів штучного інтелекту", ""),
    ("Список використаних джерел", ""),
    ("Додатки", ""),
]
for title, _ in toc_entries:
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(f"{title} ").font.name = FONT_NAME
    p.add_run("....................... ").font.name = FONT_NAME
    p.add_run("[с.]").font.name = FONT_NAME

# =============================================================================
# ВСТУП — clause 5.1, mandatory
# =============================================================================
heading("Вступ")
for prompt in [
    "Актуальність теми: чому ця задача варта вирішення (2-4 речення).",
    "Мета роботи: одне речення-результат (з проєктної хартії, сесія 5.2).",
    "Завдання дослідження: перелік 3-5 конкретних завдань (SMART-перевірені "
    "цілі з сесії 5.2 — кожне завдання відповідає розділу/підрозділу нижче).",
    "Об'єкт дослідження / Предмет дослідження.",
    "Коротка характеристика використаних методів і засобів "
    "(мова програмування, бібліотеки, датасет).",
]:
    placeholder(prompt)

# =============================================================================
# РОЗДІЛ 1 — theoretical justification (rubric: ТО, 10 points)
# =============================================================================
heading("Розділ 1. Теоретичне обґрунтування обраного методу")
placeholder(
    "Опишіть обраний метод ШІ: як він працює концептуально, чому саме "
    "цей метод підходить для вашої задачі (а не очевидна альтернатива). "
    "Спирайтесь на 2-3 джерела з незалежного дослідження сесії 5.2 — "
    "порівняйте власний вибір з тим, як задачу вирішували інші."
)
placeholder(
    "Опис даних / джерела задач: походження, обсяг, ключові характеристики "
    "(з практичних завдань сесії 5.4)."
)

# =============================================================================
# РОЗДІЛ 2 — technical solution & results (rubric: ТР, 15 points)
# =============================================================================
heading("Розділ 2. Опис технічного рішення та отриманих результатів")
placeholder(
    "Архітектура рішення: етапи конвеєра (діаграма вітається — див. "
    "приклади Mermaid-схем у лекціях курсу), використані бібліотеки/"
    "фреймворки, ключові параметри."
)
placeholder(
    "Опис реалізації: що саме було побудовано (сесія 5.4 — 'скелет', "
    "потім повна версія), нетривіальні рішення та чому вони прийняті."
)
placeholder(
    "Отримані результати основного рішення: метрики на тестовій вибірці "
    "(таблиця/цифри з сесії 5.5)."
)

# =============================================================================
# РОЗДІЛ 3 — baseline comparison & analysis (rubric: АРВ, 10 points)
# =============================================================================
heading("Розділ 3. Порівняння з базовою лінією та аналіз результатів")
placeholder(
    "Опис базової лінії (baseline): який саме тривіальний метод "
    "використано і чому він є чесною нижньою межею порівняння "
    "(узгоджено на сесії 5.2)."
)
placeholder(
    "Таблиця порівняння: baseline vs. основне рішення, однакова тестова "
    "вибірка / протокол оцінювання (сесія 5.5)."
)
placeholder(
    "Аналіз результатів: чи стабільний розрив між методами (перевірка на "
    "кількох розбиттях), розбір конкретних кейсів (найгірші помилки, "
    "матриця плутанини тощо — сесія 5.6)."
)

# =============================================================================
# ВИСНОВКИ — clause 5.3, mandatory
# =============================================================================
heading("Висновки")
placeholder(
    "1. Що виявлено: головний результат порівняння, точна цифра "
    "(не просто 'краще'/'гірше')."
)
placeholder(
    "2. Що це означає: чи досягнуто мети з проєктної хартії (сесія 5.2)."
)
placeholder(
    "3. Обмеження власного порівняння та напрямок подальшої роботи "
    "(сесія 5.6 — 'обмеження, яке треба назвати')."
)

# =============================================================================
# ДЕКЛАРАЦІЯ ПРО ВИКОРИСТАННЯ ЗАСОБІВ ШІ — course-specific, required by
# Law of Ukraine "Про академічну доброчесність" (№ 4742-IX, 2026): disclosure
# of AI use, not the use itself, is what the law makes mandatory.
# =============================================================================
heading("Декларація про використання засобів штучного інтелекту")
body(
    "Закон України «Про академічну доброчесність» (№ 4742-IX, 2026) вимагає "
    "прозорого розкриття використання засобів штучного інтелекту в "
    "академічній роботі: саме використання ШІ не є порушенням, а "
    "приховування цього факту — є, і прирівнюється до академічного плагіату."
)
body(
    "Вкажіть у таблиці нижче кожен застосований інструмент ШІ. Якщо ШІ не "
    "використовувався взагалі, залиште таблицю порожньою та напишіть прямо: "
    "«Засоби генеративного ШІ не використовувались при підготовці цієї "
    "роботи»."
)

table = doc.add_table(rows=1, cols=3)
table.style = "Table Grid"
for cell, text in zip(
    table.rows[0].cells,
    ["Інструмент (назва, версія)", "Завдання / етап роботи", "Чому ШІ було доречним саме тут"],
):
    p = cell.paragraphs[0]
    p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run(text)
    run.bold = True
    run.font.name = FONT_NAME
    run.font.size = Pt(12)
for _ in range(3):
    for cell in table.add_row().cells:
        p = cell.paragraphs[0]
        p.paragraph_format.first_line_indent = Cm(0)
        run = p.add_run("")
        run.font.name = FONT_NAME
        run.font.size = Pt(12)

doc.add_paragraph()
body(
    "Підтверджую, що самостійний інтелектуальний внесок автора становить "
    "основну частину цієї роботи, і я готовий(-а) пояснити будь-який її "
    "фрагмент, включно з тим, де застосовувався ШІ, на вимогу керівника "
    "(див. course-project/brief.md)."
)

# =============================================================================
# СПИСОК ВИКОРИСТАНИХ ДЖЕРЕЛ — clause 5.5, required if the text cites anything
# =============================================================================
heading("Список використаних джерел")
placeholder(
    "Оформіть за вимогами ДСТУ 8302:2015 (бібліографічний опис) або за "
    "стилем, узгодженим з керівником. Включіть усі джерела, на які є "
    "посилання в тексті (Розділ 1 та практичні завдання незалежного "
    "дослідження)."
)

# =============================================================================
# ДОДАТКИ — clause 6, optional
# =============================================================================
heading("Додатки")
placeholder(
    "За потреби: лістинги коду, додаткові графіки/таблиці, скріншоти "
    "роботи застосунку. Видаліть цей розділ повністю, якщо додатків немає."
)

# --- header: page number, top-right, no trailing period (clause 7.3.1) -----
header = section.header
header_p = header.paragraphs[0]
header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
header_p.paragraph_format.first_line_indent = Cm(0)
add_page_number_field(header_p)

# Title page carries no printed page number (clause 7.3.3): suppress it via
# "different first page" on this section.
sectPr = section._sectPr
titlePg = OxmlElement("w:titlePg")
sectPr.append(titlePg)

doc.save("explanatory-note-template.docx")
print("Wrote explanatory-note-template.docx")
