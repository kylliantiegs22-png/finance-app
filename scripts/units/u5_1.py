import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SG = F['sgRate']; CT = F['contributionsTax']
SUP = [('ATO: Super guarantee', 'https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee'), ('ASIC Moneysmart: Super', 'https://moneysmart.gov.au/')]
register_concepts({'super-guarantee': 'The super guarantee', 'super-preservation': 'Preservation: locked until later', 'super-tax': 'Why super is taxed lightly', 'super-growth': 'Super compounds for decades'})
register_terms({'super guarantee': 'The employer payment, a set percentage of your ordinary earnings, that must go into your super fund on top of your pay.',
                'preservation age': 'The age from which you can usually start to access your super, once you meet a condition such as retiring. It is 60 for people born after 30 June 1964.'})

L = Lesson('5.1', 'What super is', 'Explain the super guarantee, preservation and why super is taxed concessionally', sources=SUP)
L.hook(slider('super-guarantee', 'Guess: a worker on **$60,000** a year. How much does the employer pay into their super fund each year, on top of the salary?', 0, 12000, 500, f'60000 * {SG} / 100', 500,
              '$7,200. The [[super guarantee]] is {{sgRate}} of earnings, paid on top of your wages, so it is money you never see in your bank.', prefix='$'))
L.tryit(tf('super-guarantee', 'True or false: employer super comes out of your take-home pay.', False,
           'It is paid on top of your wages. Your payslip shows it as a separate line to your fund.'))
L.core('The super guarantee', 'Super is money set aside for retirement. Employers must pay **{{sgRate}}** of most employees\' ordinary earnings into a super fund. It is separate from your pay, and the fund invests it for you until you can use it.',
       v_steps('Employer pays {{sgRate}} on top', 'Your fund invests it', 'You use it in retirement'))
L.core('Locked away: preservation', 'Super is **preserved**: you generally cannot take it out until you reach your [[preservation age]] (60 for most people today) and meet a condition, such as retiring. That lock protects it from being spent early, and it is why super grows for decades.',
       v_stat('Preserved until about 60+', 'with a condition such as retiring'))
L.core('Why it is taxed lightly', 'To encourage saving, super gets **concessional** tax. Contributions from your employer are usually taxed at {{contributionsTax}} going in, and fund earnings are taxed at up to {{contributionsTax}}, which is often below a worker\'s own marginal rate. In retirement, pensions up to a limit are generally tax-free.',
       v_compare(('Salary', ['Taxed at your rate', 'Up to {{taxRate5}} at the top']), ('Super', ['{{contributionsTax}} on contributions', 'Earnings taxed lightly'])))
L.example('Worked example: Jess\'s first decade', 'Jess, a nurse, earns **$60,000**, so **$7,200** a year goes into her fund. Assume 5% a year growth and no fees, and ignore pay rises. This is an illustration only.',
          v_steps('$7,200 × 10 years = **$72,000** put in', 'With 5% growth about **$90,560**', 'The growth adds around $18,560'))
L.guided(num('super-guarantee', 'Super on a $60,000 salary at the guarantee rate?', f'60000 * {SG} / 100', '$60,000 × 12% = $7,200.', prefix='$', hint='12% of $60,000.'))
L.guided(num('super-guarantee', 'How much goes into super each month on that salary?', f'60000 * {SG} / 100 / 12', '$7,200 ÷ 12 = $600 a month.', prefix='$', hint='Yearly amount ÷ 12.'))
L.guided(mcq('super-preservation', 'Who can usually take super out at age 40, with no special condition?', ['Almost no one, as it is preserved', ('Anyone, any time', 'Super is locked until preservation age.'), ('Only high earners', 'Rules do not depend on income.')], 0, 'Super is preserved until preservation age and a condition are met.', hint='What does preserved mean?'))
L.guided(tf('super-tax', 'True or false: super is taxed more heavily than ordinary salary for most people.', False, 'Concessional tax rates usually mean super is taxed less than a worker\'s marginal rate.', hint='Think of the lower tax on contributions.'))
L.independent(num('super-guarantee', 'A worker earns $85,000. Super at the guarantee rate?', f'85000 * {SG} / 100', '$85,000 × 12% = $10,200.', prefix='$'))
L.independent(num('super-tax', 'Contributions tax of 15% on a $7,200 contribution. How much lands in the fund?', f'7200 * (100 - {CT}) / 100', '$7,200 × 85% = $6,120.', prefix='$', d=2))
L.independent(num('super-growth', 'Contributions of $7,200 a year for 10 years at 5% (end of each year). Balance, to the nearest $10?', '7200 * ((1.05^10 - 1) / 0.05)', 'About $90,560.', prefix='$', tol=10, d=3))
L.apply('Find your fund', 'Log in to myGov, or check a payslip, to find which super fund you have and its latest balance. Student or just started work? Look for the fund name on your first payslip.', 'Note your **fund** and **balance**.')
L.recap('Employers pay {{sgRate}} super on top of your wages.', 'Super is preserved until preservation age plus a condition.', 'Concessional tax helps it grow over decades.')
L.review(num('super-guarantee', 'Super at {{sgRate}} on a $40,000 salary?', f'40000 * {SG} / 100', '$40,000 × 12% = $4,800.', prefix='$', d=1))
L.review(tf('super-preservation', 'True or false: super can be withdrawn freely at any time.', False, 'It is preserved until you meet conditions of release.'))
L.review(mcq('super-guarantee', 'Who pays the super guarantee?', ['Your employer', ('You, out of take-home pay', 'It is paid on top.'), ('The ATO', 'The ATO collects and checks.')], 0, 'Employers pay it on top of wages.'))
L.review(blank('super-tax', 'Super is taxed ___ than most salaries.', ['less', 'more'], 0, 'Concessional rates are generally lower than a marginal rate.'))
print(L.write())
