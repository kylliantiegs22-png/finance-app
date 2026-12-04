import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
ML = F['medicareLevy']
register_concepts({'medicare-levy': 'Medicare levy', 'medicare-surcharge': 'Medicare levy surcharge', 'tax-on-top': 'Levy on top of income tax'})
register_terms({'medicare levy': 'A tax of 2% of your taxable income that helps fund Medicare, Australia\'s public health system.',
                'medicare levy surcharge': 'An extra tax on higher earners who do not hold appropriate private hospital cover. It is separate from the Medicare levy.'})

L = Lesson('4.3', 'Medicare levy and surcharge', 'Explain the 2% levy and when the surcharge applies without private hospital cover',
           sources=[('ATO: Medicare levy', 'https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents'), ('ASIC Moneysmart: Private health insurance', 'https://moneysmart.gov.au/')])
L.hook(slider('medicare-levy', 'Guess: how much **Medicare levy** does someone earning **$60,000** pay in a year?', 0, 3000, 100, f'60000 * {ML} / 100', 200,
              '$1,200. The [[medicare levy]] is {{medicareLevy}} of taxable income, on top of income tax.', prefix='$'))
L.tryit(tf('medicare-levy', 'True or false: the Medicare levy is part of your income tax bracket rates.', False,
           'It is a separate {{medicareLevy}} charge on top of income tax, collected in the same return.'))
L.core('The levy: 2% on top', 'The [[medicare levy]] helps fund Australia\'s public health system. For most residents it is **{{medicareLevy}} of taxable income**, added to the tax from the brackets. Some low-income earners pay a reduced levy or none, so check your own situation.',
       v_steps('Income tax from brackets', '+ Medicare levy ({{medicareLevy}})', '= total tax before offsets'))
L.core('The surcharge: a nudge', 'The [[medicare levy surcharge]] is an extra tax on higher earners who do not hold appropriate private hospital cover. Income limits apply, and they change over time. For some people, taking out hospital cover costs less than paying the surcharge.',
       v_compare(('Has hospital cover', ['No surcharge']), ('No cover, income above limit', ['Surcharge applies'])))
L.core('Cover is a choice, not a rule', 'No one has to take private health cover. The surcharge is just a cost to weigh: compare the surcharge you would pay, the price of a policy and what it actually covers. For many students and lower-income earners it never applies.',
       v_stat('Compare, then decide', 'surcharge vs cost of cover vs what you get'))
L.example('Worked example: Mia\'s levy', 'Mia, a nurse on **$60,000**, pays income tax of $8,520. The {{medicareLevy}} levy adds **$1,200**, so before offsets her total is **$9,720**.',
          v_steps('Income tax: **$8,520**', 'Medicare levy: $60,000 × 2% = **$1,200**', 'Total: **$9,720**'))
L.guided(num('medicare-levy', 'Medicare levy on $85,000 of taxable income?', f'85000 * {ML} / 100', '$85,000 × 2% = $1,700.', prefix='$', hint='2% of $85,000.'))
L.guided(num('tax-on-top', 'Mia\'s income tax is $8,520 and her levy is $1,200. What is the total?', '8520 + 1200', '$8,520 + $1,200 = $9,720.', prefix='$', hint='Add the two.'))
L.guided(mcq('medicare-surcharge', 'Who may owe the Medicare levy surcharge?', ['Higher earners without appropriate private hospital cover', ('Anyone with a Medicare card', 'Most people pay only the levy.'), ('People with hospital cover', 'Cover avoids the surcharge.')], 0, 'The surcharge is aimed at higher earners who skip private hospital cover.', hint='Which two things must be true?'))
L.guided(match('medicare-levy', 'Match each term to what it is.', [('Medicare levy', '{{medicareLevy}} of taxable income'), ('Surcharge', 'Extra tax if no hospital cover'), ('Income tax brackets', 'Slices taxed at rising rates')], 'The levy is a flat percentage, the surcharge is a conditional extra, and the brackets are the main income tax.', hint='Which is flat, which is conditional?'))
L.independent(num('medicare-levy', 'Medicare levy on $72,000 of taxable income?', f'72000 * {ML} / 100', '$72,000 × 2% = $1,440.', prefix='$', d=2))
L.independent(num('medicare-levy', 'Mia\'s levy is $1,200 for the year. What is that per month?', '1200 / 12', '$1,200 ÷ 12 = $100 a month.', prefix='$', d=2))
L.independent(num('tax-on-top', 'Income tax $14,520 plus levy on $80,000 (use 2%). Total before offsets?', f'14520 + 80000 * {ML} / 100', '$14,520 + $1,600 = $16,120.', prefix='$', d=3))
L.apply('Weigh the surcharge', 'If you earn near the surcharge limits, ask a policy provider for a hospital cover quote and check the current surcharge on the ATO site.', 'Compare **cover cost vs surcharge**.')
L.recap('The levy is {{medicareLevy}} of taxable income, on top of income tax.', 'The surcharge hits higher earners without hospital cover.', 'Compare surcharge, cover cost and benefits before deciding.')
L.review(num('medicare-levy', 'Levy on $50,000 at 2%?', '50000 * 0.02', '$50,000 × 2% = $1,000.', prefix='$', d=1))
L.review(tf('medicare-surcharge', 'True or false: the surcharge is the same as the Medicare levy.', False, 'The levy applies broadly. The surcharge is an extra for higher earners without cover.'))
L.review(blank('medicare-levy', 'The Medicare levy helps fund the public ___ system.', ['health', 'transport'], 0, 'Medicare is Australia\'s public health system.'))
L.review(mcq('tax-on-top', 'The Medicare levy is…', ['Charged on top of income tax', ('Instead of income tax', 'You pay both.'), ('Refunded in full', 'It is a real tax.')], 0, 'It is added to your income tax.'))
print(L.write())
