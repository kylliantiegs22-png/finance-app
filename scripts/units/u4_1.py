import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
T0, T2, T3 = F['taxFreeThreshold'], F['taxTop2'], F['taxTop3']
R2, R3 = F['taxRate2'], F['taxRate3']
TAX45 = f'({T2} - {T0}) * {R2} / 100'            # tax at the top of the second bracket
def tax(income):  # tax for incomes in the 2nd and 3rd brackets, as a calc string
    return f'({T2} - {T0}) * {R2} / 100 + ({income} - {T2}) * {R3} / 100'
register_concepts({'tax-free-threshold': 'The tax-free threshold', 'marginal-rate': 'Marginal tax rates', 'average-tax-rate': 'Average tax rate'})
register_terms({'marginal tax rate': 'The tax rate on your next dollar of income. Only the dollars inside a bracket are taxed at that bracket\'s rate.',
                'tax-free threshold': 'The first slice of a resident\'s yearly income that is taxed at 0%.'})

L = Lesson('4.1', 'How income tax works', 'Calculate tax on a salary using marginal rates and the tax-free threshold',
           sources=[('ATO: Tax rates – Australian residents', 'https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents'), ('ASIC Moneysmart: Tax', 'https://moneysmart.gov.au/')])
L.hook(slider('marginal-rate', 'Guess: a resident earns **$60,000** a year. Roughly how much income tax do they pay (before the Medicare levy and offsets)?', 0, 20000, 500, tax(60000), 1000,
              'About $8,520. The first {{taxFreeThreshold}} is tax-free, the next slice is taxed at {{taxRate2}} and only the rest at {{taxRate3}}. Not all of $60,000 is taxed at 30%.', prefix='$'))
L.tryit(tf('marginal-rate', 'True or false: if a pay rise pushes you into a higher tax bracket, **all** your income is now taxed at the higher rate.', False,
           'Only the dollars inside the new bracket are taxed at the higher rate. A pay rise never leaves you with less take-home pay.'))
L.core('Tax in slices', 'Australia taxes resident income in slices. The first {{taxFreeThreshold}} is the [[tax-free threshold]]: **0%**. Income from there to {{taxTop2}} is taxed at {{taxRate2}}, up to {{taxTop3}} at {{taxRate3}}, and so on up. Each slice has its own rate.',
       v_steps('Up to {{taxFreeThreshold}}: **0%**', '{{taxFreeThreshold}} to {{taxTop2}}: **{{taxRate2}}**', '{{taxTop2}} to {{taxTop3}}: **{{taxRate3}}**', 'Higher bands: 37%, then 45%'))
L.core('Marginal vs average', 'Your [[marginal tax rate]] is the rate on your **next** dollar. Your **average** rate is total tax ÷ total income, and it is always lower. At $60,000 the marginal rate is {{taxRate3}}, but the average is about 14%.',
       v_stat('Marginal {{taxRate3}}, average 14%', 'at $60,000 a year, before Medicare and offsets'))
L.core('Why a rise is always good', 'A pay rise of $1,000 at a {{taxRate3}} marginal rate leaves you $700 richer after income tax, not $0. Moving into a higher bracket is never a reason to turn down extra work or a raise. The higher rate applies only to the dollars above the line.',
       v_compare(('Myth', ['A raise takes me into a higher bracket and I lose money']), ('Reality', ['Only the extra dollars are taxed more', 'You still keep most of the raise'])))
L.example('Worked example: Jordan\'s $60,000', 'Jordan, a first-year electrician, earns **$60,000**. Add the slices: the tax-free band costs nothing, then {{taxRate2}} of the middle band, then {{taxRate3}} of the rest.',
          v_steps('{{taxFreeThreshold}} × 0% = **$0**', '($45,000 − {{taxFreeThreshold}}) × 15% = **$4,020**', '($60,000 − $45,000) × 30% = **$4,500**', 'Total **$8,520**, average 14.2%'))
L.guided(num('marginal-rate', 'Tax on $30,000? The first {{taxFreeThreshold}} is tax-free and the rest is taxed at the second-bracket rate.', f'({30000} - {T0}) * {R2} / 100', '($30,000 − {{taxFreeThreshold}}) × 15% = $1,770.', prefix='$', hint='Taxable part: $30,000 − {{taxFreeThreshold}}.'))
L.guided(num('marginal-rate', 'Tax on $45,000, the top of the 15% band?', TAX45, '($45,000 − {{taxFreeThreshold}}) × 15% = $4,020.', prefix='$', hint='Tax on the middle slice only.'))
L.guided(mcq('tax-free-threshold', 'A resident earns $16,000 in a year. How much income tax do they pay on it?', ['None, it is under the tax-free threshold', ('15% of $16,000', 'The first {{taxFreeThreshold}} is taxed at 0%.'), ('30% of $16,000', 'That rate applies much higher up.')], 0, 'Income up to the threshold is taxed at 0%, so $16,000 is tax-free (before any other rules).', hint='Compare $16,000 with the threshold.'))
L.guided(num('marginal-rate', 'Jordan earns a $1,000 raise at a 30% marginal rate. How much extra does Jordan keep after income tax?', f'1000 - 1000 * {R3} / 100', '$1,000 − $300 of tax = $700 kept.', prefix='$', d=2, hint='Take 30% off the raise.'))
L.guided(num('average-tax-rate', 'Jordan\'s tax is $8,520 on $60,000. What is the average tax rate, to one decimal?', '8520 / 60000 * 100', '$8,520 ÷ $60,000 = 14.2%.', suffix='%', tol=0.1, d=2, hint='Total tax ÷ total income.'))
L.independent(num('marginal-rate', 'Priya earns $80,000. Tax on income, before Medicare and offsets?', tax(80000), '$4,020 + ($80,000 − $45,000) × 30% = $14,520.', prefix='$', d=3))
L.independent(num('marginal-rate', 'Priya gets a $5,000 raise. How much of it does she keep after income tax at 30%?', f'5000 - 5000 * {R3} / 100', '$5,000 − $1,500 = $3,500.', prefix='$', d=2))
L.independent(num('average-tax-rate', 'Priya\'s average tax rate at $80,000 (tax $14,520), to one decimal?', '14520 / 80000 * 100', '$14,520 ÷ $80,000 = 18.15%, so about 18.2%.', suffix='%', tol=0.1, d=3))
L.apply('Find your slice', 'Take your own (or a typical) yearly income, or use $50,000. Mark which bracket the **last dollar** falls in.', 'Work out your **marginal tax rate**.')
L.recap('Income is taxed in slices, starting with a tax-free threshold.', 'Marginal rate is the next dollar; average rate is lower.', 'A raise never leaves you worse off.')
L.review(num('tax-free-threshold', 'How much of a resident\'s first $25,000 is tax-free (use the threshold)?', f'{T0}', 'The first {{taxFreeThreshold}} is taxed at 0%.', prefix='$', d=1))
L.review(num('marginal-rate', 'Tax on a $10,000 slice taxed at 15%?', '10000 * 0.15', '$10,000 × 15% = $1,500.', prefix='$', d=1))
L.review(tf('average-tax-rate', 'True or false: your average tax rate is always lower than your top marginal rate.', True, 'The tax-free and lower slices pull the average below the marginal rate.'))
L.review(mcq('marginal-rate', 'Which describes the marginal tax rate?', ['The rate on your next dollar', ('Total tax ÷ total income', 'That is the average rate.'), ('The tax-free rate', 'It is not that.')], 0, 'Marginal means the rate on the extra dollar.'))
print(L.write())
