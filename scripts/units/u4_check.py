import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
T0, T2 = F['taxFreeThreshold'], F['taxTop2']; R2, R3, ML = F['taxRate2'], F['taxRate3'], F['medicareLevy']
qs = [
 num('marginal-rate', 'Tax on $45,000 of income, before the Medicare levy and offsets?', f'({T2} - {T0}) * {R2} / 100', '($45,000 − {{taxFreeThreshold}}) × 15% = $4,020.', prefix='$', d=2),
 tf('marginal-rate', 'True or false: a pay rise can leave you with less take-home pay because it pushes you into a higher bracket.', False, 'Only the extra dollars are taxed at the higher rate, so you always keep more.'),
 num('average-tax-rate', 'Tax of $8,520 on $60,000. Average tax rate, to one decimal?', '8520 / 60000 * 100', '$8,520 ÷ $60,000 = 14.2%.', suffix='%', tol=0.1, d=2),
 num('payslip-lines', 'Gross pay $2,400 a fortnight, tax withheld $380. Net pay?', '2400 - 380', '$2,400 − $380 = $2,020.', prefix='$'),
 mcq('tfn', 'Who should you give your TFN to?', ['Your employer, bank and the ATO', ('Anyone who asks online', 'Keep it private.'), ('Nobody, ever', 'Your employer needs it to withhold the right tax.')], 0, 'Share it only with trusted parties.'),
 num('medicare-levy', 'Medicare levy on $50,000 of taxable income?', f'50000 * {ML} / 100', '$50,000 × 2% = $1,000.', prefix='$'),
 mcq('deduction-rules', 'Which is usually deductible?', ['Tools your job requires, not reimbursed', ('Daily commute to your usual workplace', 'A private cost.'), ('Everyday clothes', 'A private cost.')], 0, 'It needs a direct link to earning your income.'),
 num('deduction-value', 'A $600 deduction at a 30% marginal rate saves how much tax?', f'600 * {R3} / 100', '$600 × 30% = $180.', prefix='$'),
 num('refund-or-bill', 'Tax withheld $5,200, tax owed $4,700. Refund?', '5200 - 4700', '$500.', prefix='$', d=2) if False else num('refund-or-bill', 'Tax withheld $5,200, tax owed $4,700. Refund?', '5200 - 4700', '$5,200 − $4,700 = $500 refund.', prefix='$', d=2),
 sort('offset-vs-deduction', 'Sort each by how it works.', ('Cuts taxable income', 'Cuts the tax itself'), [('A work-related deduction', 0), ('A tax offset', 1), ('LITO', 1), ('A deductible course fee', 0)], 'Deductions work on income; offsets work on tax.'),
 num('cgt-discount', 'A $4,000 gain on shares held 2 years. How much is counted after the 50% discount?', f"4000 * {F['cgtDiscount']} / 100", '$4,000 × 50% = $2,000.', prefix='$'),
 num('debt-avalanche', 'Earlier unit: monthly interest on $3,000 at 24% a year?', '3000 * 0.24 / 12', '$3,000 × 24% ÷ 12 = $60.', prefix='$'),
]
write_check(4, 'Unit 4 check: Tax in Australia', qs)
print('ok')
