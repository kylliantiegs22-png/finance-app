import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASX: Company announcements', 'https://www.asx.com.au/'), ('ASIC: Company financial reports', 'https://asic.gov.au/')]
register_concepts({'annual-report': 'Parts of an annual report', 'report-numbers': 'Finding the key numbers', 'report-flags': 'Red flags in a report'})
register_terms({'annual report': 'A yearly document listing a company\'s results, financial statements, directors\' report, auditor\'s report and notes.',
                'notes': 'The pages after the financial statements that explain accounting policies and break down numbers. Read them for detail and risks.',
                'going concern': 'The assumption that a company will keep operating for the next year. An auditor flags doubts about it.'})

L = Lesson('10.8', 'Reading an annual report', 'Find the key numbers in a real ASX company\'s annual report', sources=SRC)
L.hook(mcq('annual-report', 'Guess: where in an [[annual report]] do you find the auditor\'s view?', ['The auditor\'s report', ('The CEO letter', 'That is management\'s view.'), ('The share price chart', 'Not audited.')], 0, 'The auditor\'s report gives an independent opinion.'))
L.tryit(tf('report-numbers', 'True or false: the [[notes]] to the accounts are worth reading.', True, 'They explain the numbers and often disclose risks.'))
L.core('The layout', 'An [[annual report]] has a CEO letter and review, a directors\' report, the three financial statements, the [[notes]] and the auditor\'s report. Start with the statements and the auditor\'s conclusion, then use the notes to understand them.',
       v_steps('Review of the year', 'Financial statements', 'Notes', 'Auditor\'s report'))
L.core('Find five numbers', 'Find revenue, net profit, operating cash flow, total debt and equity. Compare this year with last year. Then compute a margin and a cash conversion check: operating cash flow ÷ net profit. If cash trails profit year after year, ask why.',
       v_stat('Five numbers, two years', 'then compare'))
L.core('Red flags', 'Watch for auditor doubts about [[going concern]], profits rising while operating cash flow falls, rising debt with falling profit, and big "one-off" items every year. Vague language and many adjustments deserve a second look.',
       v_compare(('Comfort', ['Clean audit', 'Cash backs profit']), ('Caution', ['Going concern doubt', 'Profit up, cash down'])))
L.example('Worked example: Tess checks a miner', 'Net profit is **$300m**, operating cash flow **$180m**. Revenue is **$2,000m**. Debt rose **$150m**. What stands out?',
          v_steps('Net margin: 300 ÷ 2,000 = **15%**', 'Cash conversion: 180 ÷ 300 = **60%**', 'Cash trails profit and debt is up: read the notes'))
L.guided(num('report-numbers', 'Net profit $200m, revenue $1,600m. Net margin?', '200 / 1600 * 100', '$200m ÷ $1,600m = 12.5%.', suffix='%', hint='Net profit ÷ revenue.'))
L.guided(num('report-numbers', 'Operating cash flow $150m, net profit $250m. Cash conversion as a percent?', '150 / 250 * 100', '$150m ÷ $250m = 60%.', suffix='%', hint='Cash ÷ profit.'))
L.guided(num('report-numbers', 'Net profit rose from $80m to $100m. Percentage growth?', '(100 - 80) / 80 * 100', '$20m ÷ $80m = 25%.', suffix='%', hint='Change ÷ old.'))
L.guided(mcq('report-flags', 'Which is a red flag?', ['Profits rising while operating cash flow falls', ('A clean audit opinion', 'That is reassuring.')], 0, 'The gap needs explaining.', hint='Which one is a warning?'))
L.independent(num('report-numbers', 'Net profit $45m, revenue $900m. Net margin?', '45 / 900 * 100', '$45m ÷ $900m = 5%.', suffix='%', d=2))
L.independent(num('report-numbers', 'Operating cash flow $210m, net profit $175m. Cash conversion?', '210 / 175 * 100', '$210m ÷ $175m = 120%.', suffix='%', d=2))
L.independent(order('annual-report', 'Sensible reading order.', ['Check the auditor\'s conclusion', 'Read the three statements', 'Compare this year with last', 'Read the notes for detail'], 'Opinion first, then numbers, then comparison and notes.', d=2))
L.apply('Do it for real', 'Download a real ASX company\'s latest annual report. Find the five numbers for two years.', 'Write one question the numbers raise.')
L.recap('Find the auditor\'s view and the three statements.', 'Compare two years and cash with profit.', 'Read the notes for risks.')
L.review(num('report-numbers', 'Net profit rose $50m to $60m. Percentage growth?', '(60 - 50) / 50 * 100', '$10m ÷ $50m = 20%.', suffix='%', d=1))
L.review(tf('report-flags', 'True or false: an auditor\'s doubt about going concern is a serious warning.', True, 'It questions whether the business will continue.'))
L.review(blank('annual-report', 'The auditor\'s ___ gives an independent opinion.', ['report', 'dividend'], 0, 'The auditor\'s report.'))
L.review(mcq('report-numbers', 'Cash conversion compares…', ['Operating cash flow with net profit', ('Revenue with debt', 'No.'), ('Dividends with equity', 'No.')], 0, 'Cash against profit.'))
print(L.write())
