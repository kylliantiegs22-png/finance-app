import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
YC = F['fhssYearCap']; TC = F['fhssTotalCap']; R3 = F['taxRate3']; CT = F['contributionsTax']
SUP = [('ATO: First Home Super Saver Scheme', 'https://www.ato.gov.au/'), ('Housing Australia', 'https://www.housingaustralia.gov.au/')]
register_concepts({'fhss-how': 'How FHSS works', 'fhss-caps': 'FHSS yearly and total limits', 'fhss-tradeoffs': 'FHSS trade-offs'})
register_terms({'fhss': 'First Home Super Saver Scheme: lets you save for a first home by making voluntary contributions to super and later releasing them, with their earnings, for a deposit.'})

L = Lesson('5.7', 'First Home Super Saver', 'Explain how FHSS lets you save a home deposit inside super', sources=SUP)
L.hook(slider('fhss-caps', 'Guess: under the [[FHSS]], the most voluntary contributions that can later be released in total is closest to…', 10000, 100000, 5000, f'{TC}', 10000,
              '{{fhssTotalCap}} in total, with up to {{fhssYearCap}} counted from each year\'s contributions.', prefix='$'))
L.tryit(tf('fhss-how', 'True or false: the FHSS lets you withdraw your **employer** super guarantee to buy a first home.', False,
           'Only your own voluntary contributions (and their earnings) can be released, not employer guarantee payments.'))
L.core('How FHSS works', 'You make extra voluntary contributions to super, before or after tax. When you buy your first home you apply to release them with their earnings for a deposit. Super\'s tax treatment can make this faster than saving outside.',
       v_steps('Make voluntary contributions', 'Apply to release them', 'Use them for a first home deposit'))
L.core('The limits', 'Only **{{fhssYearCap}}** of voluntary contributions per year count, and **{{fhssTotalCap}}** in total, plus earnings. Other conditions apply, such as being a first home buyer and buying within a set time of release. Always check the ATO for current rules.',
       v_stat('{{fhssYearCap}} a year, {{fhssTotalCap}} total', 'FHSS limits on contributions that count'))
L.core('Trade-offs', 'Money released is taxed at your marginal rate with a tax offset, and you must buy or build within the time limit or face tax on the money. If you change your mind, it stays locked as normal super. Compare it with other saving and with the home buyer schemes in Unit 8.',
       v_compare(('Upside', ['Concessional tax on the way in', 'Faster deposit growth']), ('Watch for', ['Release tax', 'Time limits, locked if unused'])))
L.example('Worked example: Mia\'s deposit', 'Mia, a nurse, wants a deposit. She salary-sacrifices **$6,000** a year. The fund taxes contributions at 15%. Compare with saving the same pay after tax at a 30% rate.',
          v_steps('After-tax saving: $6,000 × 70% = **$4,200**', 'Into the fund: $6,000 × 85% = **$5,100**', 'Fund starts **$900** ahead, before release tax'))
L.guided(num('fhss-caps', 'The total release limit is $50,000, with at most $15,000 counting per year. What is the fewest full years to reach $50,000?', '4', 'Three years gives $45,000, so you need a fourth year: $15,000 × 4 = $60,000 would pass $50,000.', suffix=' years', d=2, hint='$15,000 × 3 is $45,000.'))
L.guided(num('fhss-tradeoffs', 'Mia saves $6,000 pre-tax at a 30% rate. After-tax, how much would the same pay give her to save?', f'6000 * (100 - {R3}) / 100', '$6,000 × 70% = $4,200.', prefix='$', hint='Take 30% off $6,000.'))
L.guided(num('fhss-tradeoffs', 'The fund receives $6,000 minus 15% contributions tax. How much?', f'6000 * (100 - {CT}) / 100', '$6,000 × 85% = $5,100.', prefix='$', hint='Take 15% off $6,000.'))
L.guided(mcq('fhss-how', 'What can be released under FHSS?', ['Your voluntary contributions and their earnings', ('Your employer\'s guarantee payments', 'Those are not releasable under FHSS.'), ('Any super you like', 'Only eligible voluntary contributions.')], 0, 'The scheme releases voluntary contributions and associated earnings.', hint='Whose money did you put in?'))
L.independent(num('fhss-tradeoffs', 'How much more does the fund start with than after-tax saving ($5,100 vs $4,200)?', '5100 - 4200', '$5,100 − $4,200 = $900.', prefix='$'))
L.independent(num('fhss-caps', 'Contributions of $12,000 a year for 4 years. How much counts towards the $50,000 limit?', f'12000 * 4', '4 × $12,000 = $48,000, still under the $50,000 limit.', prefix='$', d=2))
L.independent(num('fhss-caps', 'Contributions of $20,000 a year. How much of one year counts, given the $15,000 yearly limit?', f'{YC}', 'Only $15,000 of each year\'s contributions counts, so $5,000 does not.', prefix='$', d=2))
L.apply('Check eligibility', 'Read the ATO FHSS page and the Housing Australia schemes. Write down the first rule that may stop you from using each one.', 'Note your **first question**.')
L.recap('FHSS releases your voluntary contributions for a first home.', 'Limits: {{fhssYearCap}} a year, {{fhssTotalCap}} total.', 'Release is taxed and has time limits.')
L.review(num('fhss-tradeoffs', 'After-tax at 30%, $3,000 of pay leaves how much?', '3000 * 0.7', '$3,000 × 70% = $2,100.', prefix='$', d=1))
L.review(tf('fhss-caps', 'True or false: FHSS has no yearly limit.', False, 'A yearly limit applies to contributions that count.'))
L.review(mcq('fhss-how', 'FHSS is mainly for…', ['Saving a first home deposit', ('Funding a holiday', 'Not the purpose.'), ('Retirement income', 'That is not what it is for.')], 0, 'It helps first home buyers.'))
L.review(blank('fhss-tradeoffs', 'Released money is taxed at your ___ rate, less an offset.', ['marginal', 'fixed'], 0, 'Release tax uses your marginal rate with an offset.'))
print(L.write())
