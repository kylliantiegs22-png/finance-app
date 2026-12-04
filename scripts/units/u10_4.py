import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('AASB 101: Presentation of financial statements', 'https://www.aasb.gov.au/'), ('ASX: Reading company reports', 'https://www.asx.com.au/')]
register_concepts({'balance-sheet': 'The balance sheet', 'current-vs-noncurrent': 'Current versus non-current', 'working-position': 'Reading the position'})
register_terms({'current assets': 'Assets expected to turn into cash within a year, such as cash, stock and money customers owe.',
                'current liabilities': 'Debts and bills due within a year.',
                'balance sheet': 'A snapshot at a date of what a business owns (assets), owes (liabilities) and what is left for owners (equity).'})

L = Lesson('10.4', 'The balance sheet', 'Read assets, liabilities and equity and tell current from non-current', sources=SRC)
L.hook(mcq('balance-sheet', 'Guess: the [[balance sheet]] shows the business…', ['At one date', ('Over a year', 'That is the income statement.')], 0, 'It is a snapshot at a date, like 30 June.'))
L.tryit(tf('balance-sheet', 'True or false: on a balance sheet, total assets equal total liabilities plus equity.', True, 'It is the accounting equation in report form.'))
L.core('A snapshot', 'The [[balance sheet]] lists assets, liabilities and equity at a single date. Assets are split into current and non-current, and so are liabilities. Total assets must equal total liabilities plus equity.',
       v_compare(('Left side', ['Assets']), ('Right side', ['Liabilities', 'Equity'])))
L.core('Current versus non-current', '[[Current assets]] (cash, stock, receivables) turn into cash within a year. Non-current assets (buildings, equipment) last longer. [[Current liabilities]] are due within a year. Non-current liabilities, such as a long loan, are due later.',
       v_steps('Current: within 12 months', 'Non-current: longer than 12 months'))
L.core('Reading the position', 'Compare current assets with current liabilities: can the business pay its short-term bills? Look at total debt against equity too. A balance sheet shows strength or strain at that date, not future profit.',
       v_stat('Current assets ÷ liabilities', 'short-term safety'))
L.example('Worked example: Mia\'s shop balance sheet', 'Current assets **$90,000**, non-current assets **$210,000**. Current liabilities **$60,000**, non-current liabilities **$100,000**. Find total assets, equity and the current ratio.',
          v_steps('Total assets: 90 + 210 = **$300,000**', 'Equity: 300 − (60 + 100) = **$140,000**', 'Current ratio: 90 ÷ 60 = **1.5**'))
L.guided(num('balance-sheet', 'Current assets $50,000, non-current $150,000. Total assets?', '50000 + 150000', '$50,000 + $150,000 = $200,000.', prefix='$', hint='Add both.'))
L.guided(num('balance-sheet', 'Total assets $200,000, liabilities $120,000. Equity?', '200000 - 120000', '$200,000 − $120,000 = $80,000.', prefix='$', hint='Assets minus liabilities.'))
L.guided(num('working-position', 'Current assets $80,000, current liabilities $40,000. Ratio?', '80000 / 40000', '$80,000 ÷ $40,000 = 2.', hint='Divide assets by liabilities.'))
L.guided(mcq('current-vs-noncurrent', 'A building a company will keep for decades is…', ['A non-current asset', ('A current asset', 'Current assets turn to cash within a year.')], 0, 'Long-lived assets are non-current.', hint='Within a year?'))
L.independent(num('balance-sheet', 'Current assets $70,000, non-current $230,000, liabilities $190,000. Equity?', '70000 + 230000 - 190000', '$300,000 − $190,000 = $110,000.', prefix='$', d=2))
L.independent(num('working-position', 'Current assets $120,000, current liabilities $100,000. Ratio?', '120000 / 100000', '120 ÷ 100 = 1.2.', tol=0.01, d=2))
L.independent(sort('current-vs-noncurrent', 'Current or non-current?', ['Current', 'Non-current'], [('Cash', 0), ('Stock to sell this year', 0), ('Factory building', 1), ('Long-term loan', 1)], 'Current means within a year.', d=1))
L.apply('Read a snapshot', 'Find a balance sheet in a real annual report. Find total assets, liabilities and equity.', 'Write whether current assets cover current liabilities.')
L.recap('The balance sheet is a snapshot at a date.', 'Current means due or convertible within a year.', 'Assets = liabilities + equity.')
L.review(num('balance-sheet', 'Total assets $400,000, liabilities $250,000. Equity?', '400000 - 250000', '$400,000 − $250,000 = $150,000.', prefix='$', d=1))
L.review(tf('balance-sheet', 'True or false: the balance sheet covers a whole year of activity.', False, 'It is a snapshot at a date.'))
L.review(blank('current-vs-noncurrent', 'Assets turning into cash within a year are ___ assets.', ['current', 'fixed'], 0, 'Current assets.'))
L.review(mcq('working-position', 'A current ratio above 1 means…', ['Current assets exceed current liabilities', ('The firm is profitable', 'Not necessarily.'), ('Debt is zero', 'No.')], 0, 'Short-term cover.'))
print(L.write())
