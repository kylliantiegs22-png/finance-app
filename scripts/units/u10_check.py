import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 mcq('accounting-users', 'Who relies on a company\'s financial statements?', ['Investors, lenders and managers', ('Nobody outside the accountant', 'Many people rely on them.')], 0, 'Many decision-makers use them.'),
 tf('accounting-standards', 'True or false: accounting standards make companies\' reports comparable.', True, 'Common rules, comparable numbers.'),
 num('acct-equation', 'Assets $180,000, liabilities $110,000. Equity?', '180000 - 110000', '$180,000 − $110,000 = $70,000.', prefix='$'),
 mcq('transactions', 'A business borrows $10,000 cash. What changes?', ['Assets and liabilities both rise by $10,000', ('Only equity rises', 'Equity does not change.')], 0, 'Cash and the loan both appear.'),
 num('ebitda', 'Revenue $700,000, other costs excluding D&A, interest and tax $480,000. EBITDA?', '700000 - 480000', '$700,000 − $480,000 = $220,000.', prefix='$'),
 num('net-profit', 'Profit before tax $100,000, tax rate 25%. Net profit?', '100000 * (1 - 0.25)', '$100,000 × 0.75 = $75,000.', prefix='$', d=3),
 sort('current-vs-noncurrent', 'Current or non-current?', ('Current', 'Non-current'), [('Cash', 0), ('Receivables', 0), ('Factory building', 1), ('Long-term loan', 1)], 'Current means within a year.'),
 num('working-position', 'Current assets $90,000, current liabilities $60,000. Current ratio?', '90000 / 60000', '90 ÷ 60 = 1.5.', tol=0.01),
 num('cf-categories', 'Operating +$100,000, investing −$70,000, financing +$10,000. Net change in cash?', '100000 - 70000 + 10000', '$100,000 − $70,000 + $10,000 = $40,000.', prefix='$'),
 num('depreciation', 'A $80,000 asset lasts 8 years. Yearly depreciation?', '80000 / 8', '$80,000 ÷ 8 = $10,000.', prefix='$'),
 tf('accrual', 'True or false: profit and cash flow are always the same.', False, 'Timing and non-cash items make them differ.'),
 num('margins', 'Net profit $30,000, revenue $500,000. Net margin?', '30000 / 500000 * 100', '$30,000 ÷ $500,000 = 6%.', suffix='%'),
 num('roe', 'Net profit $80,000, equity $500,000. ROE?', '80000 / 500000 * 100', '$80,000 ÷ $500,000 = 16%.', suffix='%'),
 mcq('report-flags', 'Which is a red flag in an annual report?', ['Profit rising while operating cash flow falls', ('A clean audit opinion', 'That is reassuring.'), ('A comparison with last year', 'That is good practice.')], 0, 'Cash should broadly follow profit.'),
]
write_check(10, 'Unit 10 check: Accounting and financial statements', qs)
print('ok')
