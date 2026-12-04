import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'help-indexation': 'HELP indexation', 'help-repayments': 'Compulsory HELP repayments', 'help-extra': 'Paying extra on HELP'})
register_terms({'indexation': 'A yearly adjustment that raises a HELP balance to keep pace with prices. It is not interest, but it still makes the balance grow if you do not repay.',
                'help debt': 'The study loan (HECS-HELP and similar) owed to the government. It is repaid through the tax system once your income passes a threshold.'})

L = Lesson('3.6', 'HECS-HELP', 'Explain indexation and compulsory repayments and when paying extra makes sense',
           sources=[('StudyAssist: HELP loans', 'https://www.studyassist.gov.au/'), ('ASIC Moneysmart: HELP loans', 'https://moneysmart.gov.au/')])
L.hook(slider('help-indexation', 'Guess: a **$30,000** [[HELP debt]] is indexed by 3% (an example rate) and you repay nothing that year. What is the balance after indexation?', 30000, 32000, 100, '30000 * 1.03', 150,
              '$30,900. Indexation lifts the balance by 3%, so a debt you ignore keeps growing with prices.', prefix='$'))
L.tryit(tf('help-indexation', 'True or false: a HELP debt is [[indexed|indexation]] with prices rather than charged interest like a bank loan.', True,
           'It works like inflation for your balance, not a bank margin. It still raises what you owe if you do not repay.'))
L.core('What a HELP debt is', 'HECS-HELP lets eligible students study now and repay later through the tax system. No repayments start until income passes a threshold. Each year the balance is [[indexed|indexation]] to keep up with prices, so it keeps its real value.',
       v_steps('Study now, repay later', 'No repayment until income passes the threshold', 'Balance indexed yearly'))
L.core('Compulsory repayments', 'Once your income passes the threshold, repayments are taken through the tax system, as a share of your income. The share rises in steps as income rises. A pay rise means a higher percentage, so check the current thresholds each year before you plan.',
       v_stat('Income-based', 'repaid via your tax, rising as income rises'))
L.core('Should you pay extra?', 'Indexation is usually lower than the cost of a card or personal loan, and often lower than what some savings earn. So extra repayments usually come after your emergency fund and high-rate debts. The choice is yours: some people pay extra for peace of mind.',
       v_compare(('Usually first', ['Emergency fund', 'High-rate debts']), ('Usually later', ['Extra HELP repayments'])))
L.example('Worked example: Aaliyah, 26', 'Aaliyah, a nurse, owes **$30,000** on her HELP debt. Take an example indexation rate of 3%, and suppose she repays **$1,800** through the tax year.',
          v_steps('Indexed: $30,000 × 1.03 = **$30,900**', 'Repaid: $30,900 − $1,800 = **$29,100**', 'Net change: debt fell by $900'))
L.guided(num('help-indexation', 'Indexation of 3% on a $24,000 HELP debt adds how many dollars?', '24000 * 0.03', '$24,000 × 3% = $720.', prefix='$', hint='3% of $24,000.'))
L.guided(num('help-repayments', 'After 3% indexation, a $24,000 debt has $1,500 repaid. What is the balance?', '24000 * 1.03 - 1500', '$24,720 − $1,500 = $23,220.', prefix='$', d=2, hint='Index first, then take off the repayment.'))
L.guided(mcq('help-extra', 'You have a card at 20% and a HELP debt indexed at about 3%. Where should extra cash usually go first?', ['The card', ('The HELP debt', 'It costs less per dollar than the card.'), ('Neither', 'High-rate debt is expensive.')], 0,
             'Pay the dearer debt first. Indexation is usually far lower than a card rate.', d=2, hint='Compare the cost per dollar owed.'))
L.guided(tf('help-repayments', 'True or false: compulsory HELP repayments are collected through the tax system once income passes a threshold.', True, 'Your repayments are worked out from your income and collected with tax.', hint='Who collects it?'))
L.independent(num('help-indexation', 'A $40,000 HELP debt is indexed by 2.5% (an example). New balance?', '40000 * 1.025', '$40,000 × 1.025 = $41,000.', prefix='$'))
L.independent(num('help-repayments', 'After that indexation, $2,000 is repaid. Balance?', '40000 * 1.025 - 2000', '$41,000 − $2,000 = $39,000.', prefix='$', d=2))
L.independent(num('help-indexation', 'A $30,000 debt is indexed by 3% each year for 2 years with no repayments. What is the balance, to the nearest dollar?', '30000 * 1.03^2', '$30,000 × 1.03^2 ≈ $31,827.', prefix='$', tol=1, d=3))
L.apply('Know your balance', 'Log in to your myGov and ATO account to see your HELP balance and last indexation. Student? Check what the next repayment threshold is.', 'Note your **balance** and your **threshold**.')
L.recap('HELP debt is indexed to prices, not charged bank-style interest.', 'Repayments are income-based and come through the tax system.', 'Extra payments usually come after the emergency fund and costly debts.')
L.review(num('help-indexation', 'A $20,000 HELP debt is indexed 4% (an example). What is added?', '20000 * 0.04', '$20,000 × 4% = $800.', prefix='$', d=1))
L.review(tf('help-extra', 'True or false: paying off a 20% card usually saves more than paying extra on HELP.', True, 'The card costs far more per dollar, so clearing it first saves more.'))
L.review(blank('help-indexation', 'HELP balances rise each year through ___.', ['indexation', 'bonuses'], 0, 'Indexation keeps the balance in step with prices.'))
L.review(mcq('help-repayments', 'When do compulsory HELP repayments start?', ['When income passes the threshold', ('On graduation day', 'Income decides when they start.'), ('Never', 'They are compulsory once income is high enough.')], 0, 'The income threshold triggers repayments.'))
print(L.write())
