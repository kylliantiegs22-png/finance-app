import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
R3 = F['taxRate3']; CT = F['contributionsTax']; LM = F['listoMax']
SUP = [('ATO: Super contributions and tax offsets', 'https://www.ato.gov.au/'), ('ASIC Moneysmart: Boosting your super', 'https://moneysmart.gov.au/')]
register_concepts({'salary-sacrifice': 'Salary sacrifice', 'personal-deductible': 'Personal deductible contributions', 'co-contribution': 'Government co-contribution', 'listo': 'LISTO'})
register_terms({'salary sacrifice': 'An agreement with your employer to send part of your pre-tax pay straight into super. It counts as a concessional contribution.',
                'co-contribution': 'Extra money the government adds to your super if you are a lower-income earner who makes an after-tax personal contribution, up to a limit.'})

L = Lesson('5.6', 'Boosting super', 'Compare salary sacrifice, personal deductible contributions, co-contribution and LISTO', sources=SUP)
L.hook(slider('salary-sacrifice', 'Guess: Ravi, on a **30%** marginal rate, puts **$5,000** of pre-tax pay into super. The fund is taxed 15% on contributions. How much tax does he save in total versus taking the cash?', 0, 2000, 50, f'5000 * ({R3} - {CT}) / 100', 100,
              '$750. His $5,000 would be taxed at 30% ($1,500) as pay, but only at 15% ($750) in the fund. The difference is $750.', prefix='$'))
L.tryit(tf('listo', 'True or false: some lower-income earners get a payment back from the government, called LISTO, to ease contributions tax.', True,
           'The Low Income Super Tax Offset effectively refunds contributions tax for eligible lower-income earners, up to {{listoMax}}.'))
L.core('Salary sacrifice', 'With [[salary sacrifice]], your employer sends part of your **pre-tax** pay into super. The fund taxes it at 15% instead of your marginal rate, so higher earners gain most. Your take-home pay falls, so check your budget.',
       v_steps('Pre-tax pay → super', 'Fund tax {{contributionsTax}} vs your rate', 'Take-home pay is lower'))
L.core('Personal deductible contributions', 'You can also pay from your own money and then claim a **tax deduction** for the contribution, which turns it into a before-tax contribution. It works like salary sacrifice, but you do it yourself and tell your fund in writing so the deduction can be claimed.',
       v_compare(('Salary sacrifice', ['Employer sends it', 'Taken before tax']), ('Personal deductible', ['You pay it', 'You claim a deduction'])))
L.core('Help for lower incomes', 'Two schemes help lower earners. The government [[co-contribution]] adds money when you make an after-tax personal contribution, up to limits. LISTO refunds contributions tax, up to {{listoMax}} a year. Eligibility depends on income, so check the ATO before you plan around either.',
       v_stat('LISTO up to {{listoMax}}', 'and co-contribution: both depend on income, check the ATO'))
L.example('Worked example: Ravi\'s $5,000', 'Ravi, on a 30% marginal rate, salary-sacrifices **$5,000**. Compare what he gives up with what the fund receives.',
          v_steps('Take-home falls by $5,000 × (1 − 30%) = **$3,500**', 'Fund receives $5,000 × (1 − 15%) = **$4,250**', 'Ravi gives up $3,500 to add $4,250'))
L.guided(num('salary-sacrifice', 'Tax on $5,000 as normal pay at 30%?', f'5000 * {R3} / 100', '$5,000 × 30% = $1,500.', prefix='$', hint='30% of $5,000.'))
L.guided(num('salary-sacrifice', 'Contributions tax on $5,000 going into the fund at 15%?', f'5000 * {CT} / 100', '$5,000 × 15% = $750.', prefix='$', hint='15% of $5,000.'))
L.guided(num('salary-sacrifice', 'How much does Ravi\'s take-home pay fall by if he sacrifices $5,000 at 30%?', f'5000 * (100 - {R3}) / 100', '$5,000 − $1,500 tax saved = $3,500.', prefix='$', d=2, hint='Sacrifice amount less the tax saved.'))
L.guided(match('personal-deductible', 'Match each way of boosting super to a description.', [('Salary sacrifice', 'Pre-tax pay via your employer'), ('Personal deductible', 'You pay, then claim a deduction'), ('Co-contribution', 'Government adds money for eligible lower earners')], 'Salary sacrifice goes through your employer, a personal deductible contribution is done by you, and the co-contribution is a government top-up.', hint='Who makes the contribution?'))
L.guided(tf('co-contribution', 'True or false: the government co-contribution is paid on after-tax personal contributions from eligible lower-income earners.', True, 'It rewards lower earners for adding their own after-tax money.', hint='Who qualifies, and what do they put in?'))
L.independent(num('salary-sacrifice', 'Saving from sacrificing $8,000 at a 37% marginal rate vs the 15% fund tax?', f"8000 * ({F['taxRate4']} - {CT}) / 100", '$8,000 × 22% = $1,760.', prefix='$', d=2))
L.independent(num('salary-sacrifice', 'Salary sacrifice $4,000 a year: how much per fortnight (26 payments), to the nearest dollar?', '4000 / 26', '$4,000 ÷ 26 ≈ $154.', prefix='$', tol=1, d=2))
L.independent(num('listo', 'A worker\'s contributions tax is $380. LISTO refunds up to {{listoMax}}. How much does she get back if she qualifies?', '380', 'LISTO refunds the contributions tax, up to the maximum, so $380 here.', prefix='$', d=2))
L.apply('Run the numbers', 'Use the Moneysmart super calculator, or your own sums, to see the take-home and tax effect of one extra contribution. Remember the cap.', 'Note **both** numbers.')
L.recap('Salary sacrifice moves pre-tax pay into super.', 'Personal deductible contributions need a deduction claim.', 'Co-contribution and LISTO help lower incomes.')
L.review(num('salary-sacrifice', 'Saving from $2,000 sacrificed at 30% vs 15% fund tax?', f'2000 * ({R3} - {CT}) / 100', '$2,000 × 15% = $300.', prefix='$', d=2))
L.review(tf('salary-sacrifice', 'True or false: salary sacrifice leaves your take-home pay unchanged.', False, 'You are giving up part of your pay now for more super later.'))
L.review(mcq('co-contribution', 'A co-contribution is…', ['Government money added to eligible lower earners\' personal contributions', ('Employer overtime', 'Different thing.'), ('A loan', 'It is a top-up, not a loan.')], 0, 'It tops up eligible after-tax contributions.'))
L.review(blank('personal-deductible', 'To claim a deduction for a personal contribution, you must tell your ___ in writing.', ['fund', 'bank'], 0, 'Your fund must acknowledge your intention to claim a deduction.'))
print(L.write())
