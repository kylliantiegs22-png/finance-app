import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
G = F['gstRate']; R3 = F['taxRate3']
register_concepts({'side-income-tax': 'Side income is taxable', 'abn-basics': 'What an ABN is', 'gst-basics': 'GST on prices', 'set-aside': 'Setting tax aside'})
register_terms({'abn': 'Australian Business Number: an 11-digit number that identifies your business to other businesses and the ATO. It is free to apply for.',
                'gst': 'Goods and services tax: a tax added to most prices. Registered businesses collect it and pass it to the ATO.',
                'sole trader': 'Someone who runs a business as an individual. Business income is taxed as part of your personal income.'})

L = Lesson('4.8', 'Side income, ABN and GST', 'Know when you need an ABN, when GST registration applies, and how side income is taxed',
           sources=[('ATO: Starting a business', 'https://www.ato.gov.au/'), ('ASIC Moneysmart: Side hustles and tax', 'https://moneysmart.gov.au/')])
L.hook(mcq('side-income-tax', 'You earn $3,000 over the year walking dogs for cash on weekends. What is true?',
           ['It is income and goes in your tax return', ('Cash payments are tax-free', 'Cash is still income.'), ('It only counts above {{taxFreeThreshold}}', 'The tax-free threshold applies to your total income, so you still declare it.')], 0,
           'Money you earn counts, however it is paid. Declare it, and the ATO works out the tax with your other income.'))
L.tryit(tf('gst-basics', 'True or false: an [[ABN]] is free to apply for, and having one means you must charge [[GST]].', False,
           'An ABN is free, but GST registration is separate. Most small businesses only need to register once they pass a turnover threshold.'))
L.core('Side income and your ABN', 'Side income is taxed with your normal income at your marginal rate. A real business, such as a **[[sole trader]]**, usually needs a free [[ABN]]. Hobby income and one-off sales may not. If unsure, ask the ATO.',
       v_steps('Side income → declare it', 'Real business → get an ABN', 'Hobby or one-off → may not need one'))
L.core('Set tax aside', 'Tax is not withheld from side-hustle earnings, so you have to save it yourself. A simple habit: set aside a share of each payment in a separate account, such as your marginal rate, and subtract business expenses you can prove before you work out what you owe.',
       v_stat('Set aside ~30%', 'of profit, if your marginal rate is 30%'))
L.core('GST in plain terms', '[[GST]] is {{gstRate}} added to most prices. A business collects it and passes it on. You must register once turnover reaches {{gstThreshold}} a year. Below that you do not charge GST, or claim GST credits.',
       v_steps('GST = {{gstRate}} of the price', 'Register at {{gstThreshold}} turnover', 'Price with GST ÷ 11 = the GST inside'))
L.example('Worked example: Aaliyah\'s side hustle', 'Aaliyah, a nurse, sells handmade candles. She earns **$8,000** in the year, spends **$1,500** on supplies, and her marginal rate is 30%.',
          v_steps('Profit: $8,000 − $1,500 = **$6,500**', 'Tax to set aside: $6,500 × 30% = **$1,950**', 'Turnover is far below the GST threshold'))
L.guided(num('side-income-tax', 'Aaliyah earns $8,000 and spends $1,500 on supplies. What is her profit?', '8000 - 1500', '$8,000 − $1,500 = $6,500.', prefix='$', hint='Income minus expenses.'))
L.guided(num('set-aside', 'At a 30% marginal rate, how much should she set aside from $6,500 profit?', f'6500 * {R3} / 100', '$6,500 × 30% = $1,950.', prefix='$', hint='Profit × rate.'))
L.guided(num('gst-basics', 'A price of $220 includes {{gstRate}} GST. How much of it is GST? (Divide by 11.)', f'220 / 11', '$220 ÷ 11 = $20 is GST, so the price before GST is $200.', prefix='$', d=2, hint='GST is one-eleventh of the total.'))
L.guided(mcq('abn-basics', 'When do you generally need an ABN?', ['When you run a business, such as a sole trader', ('When you get a pay slip from your job', 'Employees do not need one for that.'), ('Never', 'Businesses use them.')], 0, 'An ABN identifies your business. Employment income does not need one.', hint='Is it business or a job?'))
L.guided(sort('side-income-tax', 'Sort each by whether it looks like business income (which may need an ABN).', ('Business-style income', 'Not business income'),
              [('Weekend dog-walking fees', 0), ('Candles you sell regularly', 0), ('Your job pay slip', 1), ('Selling your old couch', 1), ('Freelance design work', 0)],
              'Regular work done for payment looks like a business. A job is employment, and selling your own used items is not a business.', hint='Is it regular work for payment?'))
L.independent(num('gst-basics', 'A tradie\'s price before GST is $450. With {{gstRate}} GST added, what does the customer pay?', f'450 * (100 + {G}) / 100', '$450 + $45 GST = $495.', prefix='$', d=2))
L.independent(num('side-income-tax', 'Sam earns $12,000 from side work and has $2,000 of expenses. At 30%, tax to set aside?', f'(12000 - 2000) * {R3} / 100', '$10,000 profit × 30% = $3,000.', prefix='$', d=2))
L.independent(num('gst-basics', 'A business has $60,000 turnover. How far below the {{gstThreshold}} GST threshold is that?', f"{F['gstThreshold']} - 60000", '$75,000 − $60,000 = $15,000 below, so registration is not yet required.', prefix='$', d=3))
L.apply('Plan the tax', 'If you earn anything on the side, open a separate savings account and name it "tax". Move a share of every payment into it.', 'Pick the **percentage** you will set aside.')
L.recap('Side income is taxed with your normal income.', 'You may need an ABN for a real business; GST registration comes later.', 'Set tax aside yourself, because none is withheld.')
L.review(num('gst-basics', '$110 including GST: how much is GST? (÷ 11)', '110 / 11', '$110 ÷ 11 = $10.', prefix='$', d=1))
L.review(tf('side-income-tax', 'True or false: cash side income does not need to be declared.', False, 'All income counts, however it is paid.'))
L.review(blank('abn-basics', 'An ABN is ___ to apply for.', ['free', 'costly'], 0, 'Applying for an ABN is free on the official site.'))
L.review(num('set-aside', 'Profit $4,000 at a 15% marginal rate. Tax to set aside?', '4000 * 0.15', '$4,000 × 15% = $600.', prefix='$', d=1))
print(L.write())
