import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
R3 = F['taxRate3']; R2 = F['taxRate2']
register_concepts({'deduction-rules': 'Three rules for a deduction', 'deduction-value': 'What a deduction is worth', 'deduction-records': 'Records you need'})
register_terms({'deduction': 'An expense you can subtract from your income before tax is worked out, because you spent it earning that income.',
                'taxable income': 'Your income minus allowable deductions. This is the figure tax is worked out on.'})

L = Lesson('4.4', 'Deductions', 'Decide whether a common expense is deductible and what records you need',
           sources=[('ATO: Deductions you can claim', 'https://www.ato.gov.au/'), ('ASIC Moneysmart: Tax', 'https://moneysmart.gov.au/')])
L.hook(mcq('deduction-rules', 'Which is usually **deductible** for an employee?',
           ['Tools your job requires that your employer did not pay for', ('Train fares to your regular workplace', 'Normal travel from home to work is private, not deductible.'), ('Your everyday lunch', 'Meals are a private cost.')], 0,
           'A [[deduction]] needs a link to earning your income. Tools for the job qualify; ordinary commuting and lunch do not.'))
L.tryit(tf('deduction-value', 'True or false: a $100 deduction saves you $100 in tax.', False,
           'It lowers your [[taxable income]] by $100, so it saves tax only at your marginal rate, for example 30 cents per dollar.', d=2))
L.core('Three rules', 'You can claim a work cost only if all three hold. If one fails, there is no valid claim. Private or domestic costs never qualify.',
       v_steps('1. Your own money, not repaid', '2. Directly related to earning income', '3. A record to prove it'))
L.core('What a deduction is worth', 'A deduction lowers taxable income, so it saves your **marginal rate** times the amount. A $1,000 claim at 30% cuts tax by $300. It is a discount, never a refund of the full cost, so spending money just to claim it makes no sense.',
       v_stat('$1,000 × 30% = $300', 'tax saved, not $1,000'))
L.core('Keep your records', 'Receipts, invoices, bank or card statements, and a simple log (such as work-from-home hours) are your proof. Photograph paper receipts and save them in one folder the day you buy. The ATO may ask for proof, so keep records for several years.',
       v_steps('Photograph the receipt', 'Save in one folder', 'Log hours and purposes'))
L.example('Worked example: Sam\'s tools', 'Sam, an apprentice mechanic on $60,000, buys **$450** of tools his employer requires and does not repay. Sam keeps the receipts. At a 30% marginal rate, what does the claim save?',
          v_steps('Deduction: **$450**', '$450 × 30% = **$135** less income tax', 'He still paid $450, so net cost is $315'))
L.guided(sort('deduction-rules', 'Sort each into usually deductible or not.', ('Usually deductible', 'Not deductible'),
              [('Tools your job needs, not reimbursed', 0), ('A work course related to your current job', 0), ('Commuting to your usual workplace', 1), ('Everyday clothes', 1), ('Your holiday', 1)],
              'Costs tied directly to earning your income can qualify. Private costs like commuting, normal clothes and holidays do not.', hint='Is it for earning income, or for your own life?'))
L.guided(num('deduction-value', 'A $400 deduction at a 30% marginal rate saves how much tax?', f'400 * {R3} / 100', '$400 × 30% = $120.', prefix='$', hint='Deduction × marginal rate.'))
L.guided(num('deduction-value', 'The same $400 deduction at a 15% marginal rate saves how much?', f'400 * {R2} / 100', '$400 × 15% = $60.', prefix='$', hint='Same amount, lower rate.'))
L.guided(mcq('deduction-records', 'You paid $80 for a work item but have lost the receipt and have no other record. Can you claim it?', ['Probably not, because you need proof', ('Yes, always', 'The ATO expects records.'), ('Yes, if it is under $100', 'There is no such blanket rule for everything.')], 0, 'No record usually means no valid claim. Keep proof.', d=2, hint='Which rule is missing?'))
L.independent(num('deduction-value', 'Priya claims $150 + $220 + $80 of work expenses at a 30% marginal rate. How much tax does it save?', f'(150 + 220 + 80) * {R3} / 100', '$450 × 30% = $135.', prefix='$', d=2))
L.independent(num('deduction-value', 'Priya\'s taxable income is $60,000 before claims. After $450 of deductions, what is it?', '60000 - 450', '$60,000 − $450 = $59,550.', prefix='$', d=2))
L.independent(num('deduction-value', 'A $1,000 claim at a 37% marginal rate saves how much?', f"1000 * {F['taxRate4']} / 100", '$1,000 × 37% = $370.', prefix='$', d=2))
L.apply('Start a claims folder', 'Create a folder in your phone for work-related receipts today. Add one photo to test it and name the folder by tax year.', 'Save your **first** receipt.')
L.recap('Claim only your own, work-related costs, with proof.', 'A deduction saves tax at your marginal rate, not 100%.', 'Keep receipts and logs for several years.')
L.review(num('deduction-value', 'A $600 deduction at a 30% marginal rate saves?', '600 * 0.3', '$600 × 30% = $180.', prefix='$', d=1))
L.review(tf('deduction-rules', 'True or false: private costs like daily commuting are usually deductible.', False, 'Travel from home to your usual workplace is a private cost.'))
L.review(mcq('deduction-records', 'What counts as a record?', ['Receipts, statements and logs', ('Memory', 'You need proof.'), ('A guess', 'The ATO wants evidence.')], 0, 'Keep documents that show what you spent and why.'))
L.review(blank('deduction-rules', 'You can claim only costs you paid with your ___ money.', ['own', 'employer\'s'], 0, 'If your employer repaid you, there is nothing to claim.'))
print(L.write())
