import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SUP = [('ATO: YourSuper comparison tool', 'https://www.ato.gov.au/calculators-and-tools/super-yoursuper-comparison-tool'), ('ASIC Moneysmart: Choosing a super fund', 'https://moneysmart.gov.au/')]
register_concepts({'super-fees': 'Super fees', 'fund-comparison': 'Comparing funds fairly', 'super-insurance': 'Insurance inside super', 'multiple-funds': 'Too many super accounts'})
register_terms({'yoursuper': 'The ATO\'s free online tool for comparing MySuper products on fees and performance.',
                'mysuper': 'A simple, low-cost default super product that funds must offer, with limits on fees and standard features.'})

L = Lesson('5.3', 'Choosing a fund', 'Compare funds on fees, returns and insurance using the YourSuper comparison tool', sources=SUP)
L.hook(slider('super-fees', 'Guess: $50,000 of super grows at 7% a year before fees for 30 years. How much more is there at the end with a **0.5%** fee than a **1.0%** fee?', 0, 80000, 2500, '50000 * 1.065^30 - 50000 * 1.06^30', 7000,
              'About $43,500 more. A half-point fee gap compounds over decades, which is why fees matter even though they look small.', prefix='$'))
L.tryit(tf('fund-comparison', 'True or false: the fund with the best one-year return is always the best choice.', False,
           'One year is luck as much as skill. Look at long-term returns after fees, plus costs and cover.', d=2))
L.core('What a fund costs', 'Funds charge **fees** from your balance: admin fees, investment fees, and sometimes insurance premiums. Unlike a bank fee you see on a bill, these quietly reduce your balance. Higher fees only help if they buy better after-fee returns, and that is not guaranteed.',
       v_steps('Admin fee', 'Investment fee', 'Insurance premiums'))
L.core('Compare using YourSuper', 'The ATO\'s [[yoursuper]] tool lists [[mysuper]] products with their fees and returns side by side, so you can compare on the same basis. Look at **fees**, **long-term net returns** and the **type of investment option**. This is general information, not a recommendation of any fund.',
       v_compare(('Look at', ['Fees', 'Long-term returns after fees']), ('Also check', ['Insurance cover', 'Investment option fits you'])))
L.core('One account is enough', 'Changing jobs can leave you with several funds and several sets of fees. Combining them can cut costs, but closing a fund can end its insurance, so check first. Your myGov account lists your funds.',
       v_steps('Find all your funds in myGov', 'Check cover before closing one', 'Roll into one chosen fund'))
L.example('Worked example: two funds', 'Ana has **$50,000** and is choosing between two funds with the same investments. Fund A charges **1.0%** a year. Fund B charges **0.5%**.',
          v_steps('A: 1.0% × $50,000 = **$500** a year', 'B: 0.5% × $50,000 = **$250** a year', 'B saves **$250** a year, rising as the balance grows'))
L.guided(num('super-fees', 'Fee of 1.0% on a $50,000 balance, per year?', '50000 * 0.01', '$50,000 × 1% = $500.', prefix='$', hint='1% of $50,000.'))
L.guided(num('super-fees', 'Fee of 0.5% on that balance?', '50000 * 0.005', '$50,000 × 0.5% = $250.', prefix='$', hint='Half of 1%.'))
L.guided(mcq('fund-comparison', 'Which tool compares MySuper funds on fees and performance?', ['The ATO\'s YourSuper comparison tool', ('A friend\'s tip', 'Compare on data, not hearsay.'), ('An advert', 'Ads show the best side.')], 0, 'YourSuper puts fees and returns side by side.', hint='It is run by the tax office.'))
L.guided(mcq('multiple-funds', 'Before closing an old super account, what should you check first?', ['Whether you would lose insurance cover', ('Nothing, just close it', 'You may lose valuable cover.'), ('The colour of the app', 'Irrelevant.')], 0, 'Closing a fund can end its insurance, so check first.', hint='What else might the account provide?'))
L.independent(num('super-fees', 'A fund charges 0.85% on an $80,000 balance. Yearly fee, to the nearest dollar?', '80000 * 0.0085', '$80,000 × 0.85% = $680.', prefix='$', d=2))
L.independent(num('super-fees', 'Two funds: 1.0% and 0.5% on an $80,000 balance. How much does the cheaper fund save in a year?', '80000 * 0.01 - 80000 * 0.005', '$800 − $400 = $400 a year.', prefix='$', d=2))
L.independent(num('super-insurance', 'A fund takes $18 a month for insurance. What is that per year?', '18 * 12', '$18 × 12 = $216 a year.', prefix='$', d=2))
L.apply('Run YourSuper', 'Find your fund\'s yearly fees and its long-term returns after fees. Then look it up in the ATO YourSuper tool and compare.', 'Note one **number** you would ask your fund about.')
L.recap('Fees and returns compound over decades.', 'Compare MySuper products on YourSuper, not on ads.', 'Check insurance before closing a fund.')
L.review(num('super-fees', '1.2% of a $30,000 balance, yearly fee?', '30000 * 0.012', '$30,000 × 1.2% = $360.', prefix='$', d=1))
L.review(tf('multiple-funds', 'True or false: several super accounts can mean paying several sets of fees.', True, 'Each fund charges its own fees, so duplicates cost more.'))
L.review(mcq('fund-comparison', 'A good comparison looks at…', ['Fees, long-term returns and cover', ('Last month\'s return only', 'That is too short a window.'), ('The logo', 'Irrelevant.')], 0, 'Compare costs and long-term results together.'))
L.review(blank('super-fees', 'Fund fees are taken from your ___.', ['balance', 'wage'], 0, 'Fees reduce what the fund holds for you.'))
print(L.write())
