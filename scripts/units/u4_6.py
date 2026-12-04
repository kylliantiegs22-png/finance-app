import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
R3 = F['taxRate3']
register_concepts({'offset-vs-deduction': 'Offset vs deduction', 'tax-offset': 'Tax offsets', 'offset-limits': 'Offsets cannot go below zero'})
register_terms({'tax offset': 'An amount taken straight off the tax you owe, dollar for dollar. Also called a rebate.',
                'lito': 'Low Income Tax Offset: a tax offset for lower and middle incomes that reduces the tax you owe, up to a maximum amount.'})

L = Lesson('4.6', 'Offsets and rebates', 'Tell a deduction from an offset and show how each changes tax payable',
           sources=[('ATO: Tax offsets', 'https://www.ato.gov.au/'), ('ATO: Tax rates – Australian residents', 'https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents')])
L.hook(mcq('offset-vs-deduction', 'At a 30% marginal rate, which cuts your tax more: a **$500 deduction** or a **$500 offset**?',
           ['The $500 offset', ('The $500 deduction', 'A deduction only saves 30% of $500.'), ('They are identical', 'One cuts income, the other cuts tax directly.')], 0,
           'A [[tax offset]] comes straight off the tax bill, so $500 saves $500. A $500 deduction saves $500 × 30% = $150.'))
L.tryit(tf('tax-offset', 'True or false: an offset reduces your taxable income, just like a deduction.', False,
           'An offset skips that step and reduces the **tax** itself, dollar for dollar.', d=2))
L.core('Two different tools', 'A **deduction** lowers your taxable income, so it saves your marginal rate times the amount. A [[tax offset]] lowers the tax itself, dollar for dollar. Same dollar value, but the offset is worth more: $500 of offset saves $500, while $500 of deduction saves $150 at 30%.',
       v_compare(('Deduction', ['Cuts income first', 'Saves amount × rate']), ('Offset', ['Cuts tax directly', 'Saves the full amount'])))
L.core('The Low Income Tax Offset', 'The [[LITO]] is an offset for lower and middle incomes, worth up to {{litoMax}}, and it reduces as income rises. You do not claim it separately: the ATO applies it when it works out your tax, and it is part of why lower earners pay little tax.',
       v_stat('Up to {{litoMax}}', 'maximum LITO, applied automatically and reducing as income rises'))
L.core('A limit to know', 'Most offsets can reduce your tax to zero but not below it. That means a tax offset cannot create a refund on its own. Check each offset on the ATO site, since eligibility rules and amounts differ and some phase out at higher incomes.',
       v_steps('Tax before offsets', '− offsets', '= tax payable (never below $0 for most offsets)'))
L.example('Worked example: Dana\'s two options', 'Dana owes **$9,000** in tax and pays a 30% marginal rate. Compare a $500 deduction with a $500 offset.',
          v_compare(('$500 deduction', ['Saves $500 × 30% = $150', 'Tax: $8,850']), ('$500 offset', ['Saves $500', 'Tax: $8,500'])))
L.guided(num('offset-vs-deduction', 'A $500 deduction at a 30% marginal rate saves how much tax?', f'500 * {R3} / 100', '$500 × 30% = $150.', prefix='$', hint='Deduction × marginal rate.'))
L.guided(num('tax-offset', 'A $500 tax offset saves how much tax?', '500', 'An offset comes straight off the tax bill: $500.', prefix='$', hint='It is dollar for dollar.'))
L.guided(num('offset-vs-deduction', 'Dana owes $9,000. After the $500 offset, what is her tax?', '9000 - 500', '$9,000 − $500 = $8,500.', prefix='$', hint='Subtract from the tax owed.'))
L.guided(sort('offset-vs-deduction', 'Sort each by how it works.', ('Cuts taxable income', 'Cuts the tax itself'),
              [('A work-related deduction', 0), ('A deductible course fee', 0), ('A tax offset', 1), ('LITO', 1), ('A rebate', 1)],
              'Deductions work on income before tax is worked out. Offsets and rebates work on the tax after it is worked out.', hint='Before the tax calculation or after it?'))
L.independent(num('offset-vs-deduction', 'A $1,200 deduction at a 37% marginal rate saves how much?', f"1200 * {F['taxRate4']} / 100", '$1,200 × 37% = $444.', prefix='$', d=2))
L.independent(num('tax-offset', 'Leo\'s tax is $320 before offsets and he has a $450 offset. What is his tax payable, if offsets cannot take it below zero?', '0', 'A non-refundable offset cannot take tax below $0. The extra $130 is lost.', prefix='$', d=3))
L.independent(num('offset-limits', 'How much of Leo\'s $450 offset is wasted (tax $320)?', '450 - 320', '$450 − $320 = $130 is unused.', prefix='$', d=3))
L.apply('Find your offsets', 'Look at the offsets section of your last tax return, or the ATO offsets page. Check which ones apply to your income.', 'Write down **one** offset you may qualify for.')
L.recap('A deduction lowers income; an offset lowers tax directly.', 'An offset saves its full value; a deduction saves its value × rate.', 'Most offsets cannot take tax below zero.')
L.review(num('offset-vs-deduction', 'A $200 deduction at 15% saves?', '200 * 0.15', '$200 × 15% = $30.', prefix='$', d=1))
L.review(tf('tax-offset', 'True or false: a $300 offset saves $300 tax if you have enough tax to absorb it.', True, 'Offsets come straight off tax, up to the amount of tax you owe.'))
L.review(mcq('offset-vs-deduction', 'Which acts on taxable income?', ['A deduction', ('An offset', 'Offsets act on tax.'), ('A rebate', 'Rebates act on tax.')], 0, 'Deductions reduce taxable income.'))
L.review(blank('tax-offset', 'Another word for a tax offset is a ___.', ['rebate', 'bracket'], 0, 'Offset and rebate mean the same here.'))
print(L.write())
