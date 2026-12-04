import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Financial analysis basics', 'https://www.cfainstitute.org/'), ('ASX: Reading company reports', 'https://www.asx.com.au/')]
register_concepts({'margins': 'Profit margins', 'roe': 'Return on equity', 'current-ratio': 'Current ratio', 'debt-equity': 'Debt-to-equity'})
register_terms({'gross margin': 'Gross profit divided by revenue: how much of each sales dollar is left after the direct cost of the goods sold.',
                'net margin': 'Net profit divided by revenue: how much of each sales dollar ends up as profit.',
                'roe': 'Return on equity: net profit divided by shareholders\' equity. It shows how much profit the owners\' money earned.',
                'debt-to-equity': 'Total debt divided by equity. A higher figure means more of the business is funded by borrowing.',
                'current ratio': 'Current assets divided by current liabilities: a check on whether short-term bills can be paid.'})

L = Lesson('10.7', 'Financial ratios', 'Calculate margins, ROE, current ratio and debt-to-equity', sources=SRC)
L.hook(slider('margins', 'Guess: a business sells **$400,000** and keeps **$40,000** as net profit. What is the [[net margin]]?', 0, 40, 1, '40000 / 400000 * 100', 1, '10%: net profit ÷ revenue.', suffix='%'))
L.tryit(tf('roe', 'True or false: [[ROE]] compares net profit with shareholders\' equity.', True, 'It shows what profit the owners\' money earned.'))
L.core('Why ratios', 'Raw dollar amounts hide quality. A $1 million profit is great for a small cafe and weak for a giant. Ratios divide one number by another so you can compare businesses and years. The method matters more than memorising formulas.',
       v_stat('Ratio = one number ÷ another', 'comparable across firms'))
L.core('Profit ratios', '[[Gross margin]] = gross profit ÷ revenue. [[Net margin]] = net profit ÷ revenue. [[ROE]] = net profit ÷ equity. Margins show how much of each sales dollar sticks. ROE shows how hard the owners\' money works.',
       v_steps('Gross margin: gross profit ÷ revenue', 'Net margin: net profit ÷ revenue', 'ROE: net profit ÷ equity'))
L.core('Safety ratios', '[[Current ratio]] = current assets ÷ current liabilities: below 1 can signal short-term strain. [[Debt-to-equity]] = debt ÷ equity: high figures mean more borrowing, so more risk when profits fall. Compare against similar companies.',
       v_compare(('Current ratio', ['Short-term safety']), ('Debt-to-equity', ['Reliance on debt'])))
L.example('Worked example: Bell Co', 'Bell Co has revenue **$2,000,000**, gross profit **$800,000**, net profit **$160,000**, equity **$1,000,000**, debt **$500,000**. Find the ratios.',
          v_steps('Gross margin: 800 ÷ 2,000 = **40%**; net margin: 160 ÷ 2,000 = **8%**', 'ROE: 160 ÷ 1,000 = **16%**', 'Debt-to-equity: 500 ÷ 1,000 = **0.5**'))
L.guided(num('margins', 'Revenue $600,000, gross profit $240,000. Gross margin?', '240000 / 600000 * 100', '$240,000 ÷ $600,000 = 40%.', suffix='%', hint='Gross profit ÷ revenue.'))
L.guided(num('roe', 'Net profit $90,000, equity $600,000. ROE?', '90000 / 600000 * 100', '$90,000 ÷ $600,000 = 15%.', suffix='%', hint='Net profit ÷ equity.'))
L.guided(num('debt-equity', 'Debt $300,000, equity $600,000. Debt-to-equity?', '300000 / 600000', '$300,000 ÷ $600,000 = 0.5.', hint='Debt ÷ equity.'))
L.guided(num('current-ratio', 'Current assets $150,000, current liabilities $200,000. Current ratio?', '150000 / 200000', '150 ÷ 200 = 0.75: below 1, so short-term strain.', tol=0.01, hint='Assets ÷ liabilities.'))
L.independent(num('margins', 'Net profit $48,000, revenue $800,000. Net margin?', '48000 / 800000 * 100', '$48,000 ÷ $800,000 = 6%.', suffix='%', d=2))
L.independent(num('roe', 'Net profit $120,000, equity $750,000. ROE?', '120000 / 750000 * 100', '$120,000 ÷ $750,000 = 16%.', suffix='%', d=2))
L.independent(num('debt-equity', 'Debt $1,200,000, equity $800,000. Debt-to-equity?', '1200000 / 800000', '$1.2m ÷ $0.8m = 1.5.', d=2))
L.independent(match('margins', 'Match each ratio to its question.', [('Net margin', 'Profit per sales dollar'), ('ROE', 'Profit on owners\' money'), ('Current ratio', 'Can it pay short-term bills?'), ('Debt-to-equity', 'How much is borrowed?')], 'Each ratio answers a different question.', d=1))
L.apply('Run a ratio', 'Find a small company\'s statements. Work out its net margin and ROE.', 'Write both.')
L.recap('Ratios let you compare size-adjusted performance.', 'Margins and ROE show profitability.', 'Current ratio and debt-to-equity show safety.')
L.review(num('margins', 'Net profit $20,000, revenue $250,000. Net margin?', '20000 / 250000 * 100', '$20,000 ÷ $250,000 = 8%.', suffix='%', d=1))
L.review(tf('debt-equity', 'True or false: higher debt-to-equity usually means more reliance on borrowing.', True, 'More debt per dollar of equity.'))
L.review(blank('roe', 'ROE compares net profit with ___.', ['equity', 'revenue'], 0, 'Shareholders\' equity.'))
L.review(mcq('current-ratio', 'A current ratio under 1 can signal…', ['Short-term strain', ('Strong growth', 'No.'), ('No debt', 'No.')], 0, 'Fewer current assets than current liabilities.'))
print(L.write())
