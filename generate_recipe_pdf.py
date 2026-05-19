from fpdf import FPDF

pdf = FPDF(format='A4')
pdf.add_page()
pdf.add_font('ArialUnicode', '', r'C:\Windows\Fonts\arial.ttf', uni=True)
pdf.add_font('ArialUnicode', 'B', r'C:\Windows\Fonts\arialbd.ttf', uni=True)
pdf.set_auto_page_break(True, margin=15)
pdf.set_font('ArialUnicode', 'B', 20)
pdf.cell(0, 12, 'Рецепт Киевского торта', ln=True, align='C')
pdf.ln(6)
pdf.set_font('ArialUnicode', '', 11)
pdf.multi_cell(0, 6, 'Полная печатная инструкция по приготовлению Киевского торта. Используйте этот PDF для печати или сохранения на устройство.', align='L')
pdf.ln(6)
pdf.set_font('ArialUnicode', 'B', 14)
pdf.cell(0, 10, 'Ингредиенты', ln=True)
pdf.set_font('ArialUnicode', '', 11)
for title, items in [
    ('Для безе', ['8–10 яичных белков', '400 г сахарной пудры', '200 г сахарного песка', '200 г грецких орехов', '1 ч. л. лимонного сока']),
    ('Для крема', ['250 г сливочного масла', '200 г сгущённого молока', '1 ч. л. ванилина', '1–2 ст. л. какао-порошка']),
    ('Для украшения', ['ореховая крошка', 'шоколадная стружка', 'карамель', 'ягоды или мята'])
]:
    pdf.set_font('ArialUnicode', 'B', 12)
    pdf.cell(0, 8, title, ln=True)
    pdf.set_font('ArialUnicode', '', 11)
    for item in items:
        pdf.cell(5)
        pdf.cell(0, 6, f'• {item}', ln=True)
    pdf.ln(2)

steps = [
    'Подготовь продукты и обжарь орехи.',
    'Взбей белки с сахаром до плотного глянцевого безе.',
    'Добавь орехи и распределяй массу кругами на пергаменте.',
    'Выпекай коржи при 120–130°C до сухой корочки.',
    'Приготовь крем из масла и сгущёнки, добавь ваниль.',
    'Собери торт слоями, укрась и охлади 6–12 часов.'
]
pdf.set_font('ArialUnicode', 'B', 14)
pdf.cell(0, 10, 'Этапы приготовления', ln=True)
pdf.set_font('ArialUnicode', '', 11)
for idx, step in enumerate(steps, 1):
    pdf.multi_cell(0, 6, f'{idx}. {step}')
    pdf.ln(1)

pdf.ln(4)
pdf.set_font('ArialUnicode', 'B', 14)
pdf.cell(0, 10, 'Советы для красивой подачи', ln=True)
pdf.set_font('ArialUnicode', '', 11)
for tip in [
    'Используй свежие продукты.',
    'Подавай на светлом фоне.',
    'Добавь ягоды и мяту для декора.',
    'Нарезай острым ножом.'
]:
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(0, 6, f'- {tip}')

pdf.output('recipe.pdf')
