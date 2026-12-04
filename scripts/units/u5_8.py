import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
TB = F['transferBalanceCap']
SUP = [('ASIC Moneysmart: Retirement income', 'https://moneysmart.gov.au/'), ('Services Australia: Age Pension', 'https://www.servicesaustralia.gov.au/')]
register_concepts({'accessing-super': 'Accessing your super', 'account-based-pension': 'Account-based pension', 'age-pension': 'Age Pension basics', 'transfer-balance-cap': 'The pension transfer cap'})
register_terms({'account-based pension': 'A retirement income stream paid from your super balance. The rest stays invested, and you choose how much to draw above a yearly minimum.',
                'age pension': 'A government payment for older Australians, reduced by income and assets tests, as a safety net rather than a replacement for savings.'})

L = Lesson('5.8', 'Retirement income', 'Describe accessing super, account-based pensions and the Age Pension basics', sources=SUP)
L.hook(slider('account-based-pension', 'Guess: Kai retires with **$600,000** and draws **$40,000** a year. Ignoring any investment growth, about how many years does it last?', 0, 30, 1, '600000 / 40000', 2,
              '15 years. That ignores earnings, which would stretch it. It shows why a balance and a spending rate are two halves of one plan.', suffix=' years'))
L.tryit(tf('accessing-super', 'True or false: you can usually use your super once you reach preservation age and meet a condition such as retiring.', True,
           'Conditions of release unlock access. Retiring after preservation age is the common one.'))
L.core('Getting at your super', 'You can generally access super once you reach preservation age and meet a condition, usually retirement. You can take a lump sum, regular payments, or a mix. Rules and tax vary, so check before you act.',
       v_steps('Reach preservation age', 'Meet a condition (e.g. retire)', 'Take a lump sum, pension or both'))
L.core('Account-based pensions', 'An [[account-based pension]] turns your balance into a regular income. The rest stays invested, so it can grow and fall with markets. You choose the payment above a yearly minimum. If you draw too much, the money runs out sooner. Up to {{transferBalanceCap}} can go into this tax-free phase.',
       v_stat('Up to {{transferBalanceCap}}', 'can move into a tax-free pension (transfer balance cap)'))
L.core('The Age Pension', 'The [[age pension]] is a government payment for older Australians, reduced by income and assets tests. It is a safety net, not a full replacement for your own savings, and the rules change. Check Services Australia for the current age and test limits, because they are not fixed.',
       v_compare(('Your super', ['You build it', 'Yours to spend']), ('Age Pension', ['Government safety net', 'Income and assets tests'])))
L.example('Worked example: Kai at 65', 'Kai, retiring, has **$600,000** in super and draws **$40,000** a year. Look at the withdrawal rate and how long it lasts without any growth.',
          v_steps('Rate: $40,000 ÷ $600,000 = **6.7%** a year', 'Without growth: $600,000 ÷ $40,000 = **15 years**', 'Growth could extend it, losses could shorten it'))
L.guided(num('account-based-pension', 'Kai draws $40,000 from $600,000. What percentage is that, to one decimal?', '40000 / 600000 * 100', '$40,000 ÷ $600,000 = 6.7%.', suffix='%', tol=0.1, hint='Draw ÷ balance × 100.'))
L.guided(num('account-based-pension', 'At $30,000 a year from $600,000 with no growth, how many years?', '600000 / 30000', '$600,000 ÷ $30,000 = 20 years.', suffix=' years', hint='Balance ÷ yearly draw.'))
L.guided(mcq('age-pension', 'What best describes the Age Pension?', ['A government payment reduced by income and assets tests', ('A guaranteed full income for everyone', 'It is tested and not for everyone.'), ('Money from your own super fund', 'It comes from the government.')], 0, 'It is a means-tested safety net.', hint='Who pays it?'))
L.guided(tf('transfer-balance-cap', 'True or false: only up to a cap, currently {{transferBalanceCap}}, can be moved into the tax-free pension phase.', True, 'The transfer balance cap limits how much goes into the tax-free retirement phase.', hint='Is there a limit?'))
L.independent(num('account-based-pension', 'A retiree has $450,000 and draws $30,000 a year. What is the draw rate?', '30000 / 450000 * 100', '$30,000 ÷ $450,000 = 6.7%.', suffix='%', tol=0.1, d=2))
L.independent(num('transfer-balance-cap', 'A super balance of $2,400,000 and a $2,100,000 transfer balance cap. How much is above the cap?', f'2400000 - {TB}', '$2,400,000 − $2,100,000 = $300,000 stays outside the pension phase.', prefix='$', d=2))
L.independent(num('account-based-pension', 'Kai\'s $600,000 earns 5% in a year, and he draws $40,000. What is the balance at year end (simple, end of year)?', '600000 * 1.05 - 40000', '$600,000 × 1.05 = $630,000, minus $40,000 = $590,000.', prefix='$', d=3))
L.apply('Sketch a retirement', 'Think of an age you would like to stop work. Write down the yearly income you would need, then divide your target balance by it.', 'Note the **years** it would last.')
L.recap('Super is usually accessed after preservation age plus a condition.', 'An account-based pension pays income while the rest stays invested.', 'The Age Pension is a means-tested safety net.')
L.review(num('account-based-pension', 'A $300,000 balance, $20,000 a year, no growth: how many years?', '300000 / 20000', '$300,000 ÷ $20,000 = 15 years.', suffix=' years', d=1))
L.review(tf('age-pension', 'True or false: the Age Pension is the same for everyone.', False, 'It is reduced by income and assets tests.'))
L.review(blank('accessing-super', 'You usually need to reach preservation age and meet a ___ of release.', ['condition', 'birthday card'], 0, 'A condition of release such as retiring.'))
L.review(mcq('transfer-balance-cap', 'The transfer balance cap limits…', ['How much can move into tax-free pension phase', ('Your salary', 'Unrelated.'), ('Fund fees', 'Unrelated.')], 0, 'It limits the tax-free retirement phase.'))
print(L.write())
