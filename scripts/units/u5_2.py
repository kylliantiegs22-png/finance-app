import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SG = F['sgRate']
SUP = [('ATO: Super guarantee', 'https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee'), ('ATO: Payday Super', 'https://www.ato.gov.au/')]
register_concepts({'super-check': 'Checking your super was paid', 'payday-super': 'Payday Super', 'unpaid-super': 'What to do if super is missing'})
register_terms({'ordinary time earnings': 'Your usual pay for your ordinary hours, which the super guarantee is worked out on. Overtime is generally not included.',
                'payday super': 'The rule that employers pay super at the same time as wages, from 1 July 2026, instead of waiting for a quarter to end.'})

L = Lesson('5.2', 'Getting paid super', 'Check your employer pays the correct rate each payday under Payday Super', sources=SUP)
L.hook(slider('super-check', 'Guess: Noah earns **$2,300** a fortnight (ordinary pay). At the guarantee rate, how much super should arrive each payday?', 0, 500, 20, f'2300 * {SG} / 100', 20,
              '$276. That is {{sgRate}} of his ordinary pay, which should show on his payslip and in his fund.', prefix='$'))
L.tryit(tf('payday-super', 'True or false: from {{paydaySuperStart}}, employers must pay super at the same time as wages, not months later.', True,
           '[[payday super]] means super arrives with each payday, so missing payments show up fast.'))
L.core('Payday Super', 'Employers used to pay super up to a quarter after you earned it. From **{{paydaySuperStart}}**, [[payday super]] has them pay it with each payday. That makes late or missing super easier to spot, and gives your money more time to earn returns.',
       v_steps('Old: paid every quarter', 'New: **paid each payday**', 'Faster, easier to check'))
L.core('How to check', 'Your super is {{sgRate}} of your [[ordinary time earnings]]. Each pay, check the payslip shows it, then check your fund\'s app or statement to see the money arrive. Compare the dates and the amount to your own working: pay × {{sgRate}}.',
       v_steps('Payslip shows super?', 'Fund shows the deposit?', 'Amount = pay × {{sgRate}}?'))
L.core('If it is missing or short', 'Ask your employer first, in writing, with dates and amounts. If it is still wrong, report it to the ATO, which chases unpaid super. It is a legal debt, so asking is fair.',
       v_steps('Ask your employer in writing', 'Keep payslips and statements', 'Report unpaid super to the ATO'))
L.example('Worked example: Noah\'s short payment', 'Noah expects **$276** on each fortnightly payday. His fund shows **$230** for the last payday. Noah checks the gap before he raises it.',
          v_steps('Expected: $2,300 × 12% = **$276**', 'Received: **$230**', 'Short by **$46**, so he asks his employer'))
L.guided(num('super-check', 'Noah is paid $2,300 ordinary pay. Expected super at the guarantee rate?', f'2300 * {SG} / 100', '$2,300 × 12% = $276.', prefix='$', hint='12% of $2,300.'))
L.guided(num('unpaid-super', 'His fund received $230. How much is he short?', '276 - 230', '$276 − $230 = $46.', prefix='$', hint='Expected minus received.'))
L.guided(num('super-check', 'Over 26 fortnights, that shortfall would add up to?', '46 * 26', '$46 × 26 = $1,196 a year, which is worth chasing.', prefix='$', d=2, hint='Short amount × 26.'))
L.guided(order('unpaid-super', 'Order what Noah should do about a short payment.', ['Check payslip and fund statement', 'Work out what he should have received', 'Write to his employer', 'Report to the ATO if still unpaid'], 'Check the facts first, then ask in writing, and escalate to the ATO if it is not fixed.', hint='Facts first, escalation last.'))
L.independent(num('super-check', 'A worker earns $1,500 a week in ordinary pay. Super per week at the guarantee rate?', f'1500 * {SG} / 100', '$1,500 × 12% = $180.', prefix='$'))
L.independent(num('super-check', 'Over a year (52 weeks), that is how much super?', f'1500 * {SG} / 100 * 52', '$180 × 52 = $9,360.', prefix='$', d=2))
L.independent(num('unpaid-super', 'Her fund shows only $150 a week. What is the yearly shortfall?', '(180 - 150) * 52', '$30 × 52 = $1,560.', prefix='$', d=3))
L.apply('Do a super check', 'Pick your most recent payday. Work out pay × {{sgRate}} and compare with the super on your payslip and your fund statement.', 'Note **any gap**.')
L.recap('Super is {{sgRate}} of ordinary earnings, paid on top.', 'Payday super means it arrives with each pay.', 'If it is short, ask in writing, then report to the ATO.')
L.review(num('super-check', 'Super at 12% on $1,000 of ordinary pay?', '1000 * 0.12', '$1,000 × 12% = $120.', prefix='$', d=1))
L.review(tf('unpaid-super', 'True or false: unpaid super is a legal debt your employer owes.', True, 'Employers must pay it, so asking is your right.'))
L.review(mcq('payday-super', 'Under payday super, super is paid…', ['With each payday', ('Once a year', 'It is more frequent.'), ('Only when you ask', 'It is the employer\'s duty.')], 0, 'Payday super lines super up with wages.'))
L.review(blank('super-check', 'Compare the super on your payslip with your ___ statement.', ['fund', 'phone'], 0, 'The fund statement shows what actually arrived.'))
print(L.write())
