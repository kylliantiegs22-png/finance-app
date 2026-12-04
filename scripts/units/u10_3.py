import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('AASB 101: Presentation of financial statements', 'https://www.aasb.gov.au/'), ('ASX: Reading company reports', 'https://www.asx.com.au/')]
register_concepts({'income-statement': 'The income statement', 'ebitda': 'EBITDA and EBIT', 'net-profit': 'From revenue to net profit'})
register_terms({'revenue': 'The money a business earns from selling its goods or services, before costs are taken off.',
                'ebitda': 'Earnings before interest, tax, depreciation and amortisation: a rough measure of operating earnings before financing and accounting charges.',
                'ebit': 'Earnings before interest and tax: profit from operations after depreciation, before financing costs and tax.',
                'net profit': 'What is left after all expenses, interest and tax. It is the "bottom line".'})

L = Lesson('10.3', 'The income statement', 'Read revenue, expenses, EBITDA, EBIT and net profit', sources=SRC)
L.hook(slider('income-statement', 'Guess: revenue $500,000, expenses $430,000. What is the profit?', 0, 200000, 10000, '500000 - 430000', 10000, '$70,000: revenue minus expenses.', prefix='$'))
L.tryit(tf('net-profit', 'True or false: [[net profit]] is the last line of the income statement.', True, 'It is the "bottom line" after all costs, interest and tax.'))
L.core('From top to bottom', 'The income statement starts with [[revenue]] and takes off costs in steps: cost of sales, operating costs, interest and tax. Each step gives a profit measure. It covers a period, such as a year, not a single day.',
       v_steps('Revenue', '− costs of sales and running costs', '− interest', '− tax = net profit'))
L.core('EBITDA and EBIT', '[[EBITDA]] is earnings before interest, tax, depreciation and amortisation. [[EBIT]] takes depreciation off but is still before interest and tax. Both show operating performance before financing and tax. They are not cash.',
       v_compare(('EBITDA', ['Before D&A, interest, tax']), ('EBIT', ['After D&A, before interest, tax'])))
L.core('Net profit', '[[Net profit]] is what is left after everything, and it belongs to shareholders. Divide it by shares to get earnings per share. A big profit can still come with little cash, which Unit 10.6 explains.',
       v_stat('Revenue − all costs', '= net profit'))
L.example('Worked example: Harbour Cafe\'s year', 'Revenue **$800,000**. Cost of sales **$280,000**, running costs **$320,000** (including **$40,000** depreciation), interest **$30,000**, tax at 25% on profit after interest. Find EBITDA, EBIT and net profit.',
          v_steps('EBITDA: 800 − 280 − (320 − 40) = **$240,000**', 'EBIT: 240 − 40 = **$200,000**', 'Profit before tax $170,000 → tax $42,500 → net **$127,500**'))
L.guided(num('ebitda', 'Revenue $600,000, cost of sales $200,000, running costs $250,000 (none is depreciation). EBITDA?', '600000 - 200000 - 250000', '$600,000 − $200,000 − $250,000 = $150,000.', prefix='$', hint='Subtract both costs.'))
L.guided(num('ebitda', 'EBITDA $150,000, depreciation $30,000. EBIT?', '150000 - 30000', '$150,000 − $30,000 = $120,000.', prefix='$', hint='Take off depreciation.'))
L.guided(num('net-profit', 'EBIT $120,000, interest $20,000. Profit before tax?', '120000 - 20000', '$120,000 − $20,000 = $100,000.', prefix='$', hint='Take off interest.'))
L.guided(tf('ebitda', 'True or false: EBITDA is the same as cash in the bank.', False, 'It ignores interest, tax and timing of cash.', hint='Think about what is left out.'))
L.independent(num('ebitda', 'Revenue $900,000, all costs except D&A, interest and tax total $640,000. EBITDA?', '900000 - 640000', '$900,000 − $640,000 = $260,000.', prefix='$', d=2))
L.independent(num('net-profit', 'Profit before tax $200,000, tax rate 30%. Net profit?', '200000 * (1 - 0.3)', '$200,000 × 0.70 = $140,000.', prefix='$', d=3))
L.independent(order('income-statement', 'Order from the top of the statement.', ['Revenue', 'EBITDA', 'EBIT', 'Net profit'], 'Costs come off step by step.', d=2))
L.apply('Read a real one', 'Open the income statement in a real annual report. Find revenue and net profit.', 'Write the net margin: net profit ÷ revenue.')
L.recap('Revenue at the top, net profit at the bottom.', 'EBITDA and EBIT are before interest and tax.', 'Profit is not cash.')
L.review(num('income-statement', 'Revenue $300,000, expenses $250,000. Profit?', '300000 - 250000', '$300,000 − $250,000 = $50,000.', prefix='$', d=1))
L.review(tf('ebitda', 'True or false: EBIT is before interest and tax.', True, 'That is what the letters say.'))
L.review(blank('net-profit', 'The last line of the income statement is ___ profit.', ['net', 'gross'], 0, 'Net profit is the bottom line.'))
L.review(mcq('income-statement', 'An income statement covers…', ['A period of time', ('One moment', 'That is the balance sheet.'), ('Only cash', 'No.')], 0, 'A year or a half-year.'))
print(L.write())
