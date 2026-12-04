import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 num('owner-costs', 'Upkeep of 1% a year on a $720,000 home. Dollars a year?', '720000 * 0.01', '1% of $720,000 = $7,200.', prefix='$'),
 tf('opportunity-cost', 'True or false: a deposit has an opportunity cost.', True, 'It could have been earning interest or returns elsewhere.'),
 num('deposit-size', 'A 20% deposit on an $850,000 home. Dollars?', '850000 * 0.2', '20% of $850,000 = $170,000.', prefix='$'),
 num('deposit-size', 'A $450,000 loan on a $500,000 home. LVR?', '450000 / 500000 * 100', '$450,000 ÷ $500,000 = 90%.', suffix='%'),
 mcq('lmi', 'Who does lenders mortgage insurance protect?', ['The lender', ('You', 'You pay for it but it protects the lender.'), ('The seller', 'Not the seller.')], 0, 'LMI protects the lender, and you pay the premium.'),
 num('offset', '$40,000 in an offset on a loan at 6%. Interest saved a year?', '40000 * 0.06', '6% of $40,000 = $2,400.', prefix='$'),
 match('loan-types', 'Match each loan feature.', [('Variable', 'Rate can change'), ('Fixed', 'Rate locked for a term'), ('Offset', 'Reduces interest on the balance')], 'Each has a different role.'),
 num('stamp-duty', 'Queensland home concession duty on $700,000? ($10,150 + $4.50 per $100 over $540,000)', 'F["qldHomeDutyBase540"] + F["qldHomeDutyRateOver540"] * (700000 - 540000) / 100', '$10,150 + $4.50 × 1,600 = $17,350.', prefix='$', d=3),
 num('excess-tradeoff', 'A higher excess saves $120 a year in premium and costs $600 more on a claim. Years of no claims to break even?', '600 / 120', '$600 ÷ $120 = 5 years.'),
 mcq('insurance-need', 'Which loss is most worth insuring?', ['Losing your income for months', ('A $40 phone case', 'Self-fund small ones.'), ('A small repair', 'Self-fund small ones.')], 0, 'Insure large losses you could not absorb.'),
 mcq('super-nomination', 'Where does super usually get decided?', ['By your fund, per its rules and your nomination', ('By your will alone', 'Super usually sits outside the will.')], 0, 'Nominate with the fund.'),
 mcq('advice-types', 'Which advice considers your own goals and finances?', ['Personal advice', ('General advice', 'Not tailored.')], 0, 'Personal advice is tailored.'),
 num('scam-signs', '$1,000 at 5% a week for 10 weeks, compounding. End value, nearest dollar?', '1000 * 1.05^10', '$1,000 × 1.05^10 ≈ $1,629.', prefix='$', tol=2, d=3),
 order('scam-response', 'Order of actions.', ['Call your bank', 'Change passwords', 'Report to Scamwatch'], 'Stop money first, then secure, then report.'),
]
write_check(8, 'Unit 8 check: Big life money', qs)
print('ok')
