import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
R3 = F['taxRate3']; CD = F['cgtDiscount']
register_concepts({'cgt-gain': 'Working out a capital gain', 'cgt-discount': 'The 12-month CGT discount', 'cgt-loss': 'Capital losses'})
register_terms({'capital gain': 'The profit when you sell an asset for more than it cost you. It is added to your income and taxed.',
                'cost base': 'What an asset cost you, including buying costs. A capital gain is the sale price minus the cost base.',
                'cgt': 'Capital gains tax: not a separate tax, but the tax on a capital gain, counted as part of your taxable income.'})

L = Lesson('4.7', 'Capital gains tax', 'Calculate a capital gain, including the 50% discount for assets held over 12 months',
           sources=[('ATO: Capital gains tax', 'https://www.ato.gov.au/'), ('ASIC Moneysmart: Tax on investments', 'https://moneysmart.gov.au/')])
L.hook(slider('cgt-discount', 'You bought shares for **$5,000** and sold them two years later for **$8,000**. At a 30% marginal rate, guess the tax on the gain.', 0, 1000, 50, f'(8000 - 5000) * (100 - {CD}) / 100 * {R3} / 100', 100,
              'About $450. The gain is $3,000, but held over 12 months only half ({{cgtDiscount}}) is taxed, so $1,500 × 30% = $450.', prefix='$'))
L.tryit(tf('cgt-gain', 'True or false: you pay [[CGT]] only when you **sell** the asset, not while you hold it.', True,
           'Tax applies when you sell (or otherwise dispose of) the asset and make a [[capital gain]], not for gains on paper.'))
L.core('The gain', 'A [[capital gain]] is the **sale price minus the [[cost base]]**. It is added to your taxable income in the year you sell and taxed at your marginal rate. Buying and selling costs usually join the cost base, shrinking the gain.',
       v_steps('Sale price − cost base', '= capital gain', 'Added to income in the year of sale'))
L.core('The 12-month discount', 'If you hold an asset **more than 12 months**, an individual only pays tax on **{{cgtDiscount}}** of the gain. Held less than 12 months, the full gain is taxed. Waiting a few days past 12 months can nearly halve the tax, so know your purchase date.',
       v_compare(('Held 12 months or less', ['Full gain added to income']), ('Held over 12 months', ['Only {{cgtDiscount}} of gain added'])))
L.core('Losses and your home', 'A **capital loss** can cancel capital gains, and unused losses carry forward to later years, but they do not reduce ordinary salary income. Your **main home** is usually exempt from CGT. Keep records of purchase dates and costs, because you need them years later.',
       v_steps('Loss cancels gains', 'Unused loss carries forward', 'Main home usually exempt'))
L.example('Worked example: Tom\'s shares', 'Tom, a young professional, buys shares for **$5,000** and sells for **$8,000** after 2 years. His marginal rate is 30%.',
          v_steps('Gain: $8,000 − $5,000 = **$3,000**', 'Discount: $3,000 × 50% = **$1,500** counted', 'Tax: $1,500 × 30% = **$450**'))
L.guided(num('cgt-gain', 'Sale price $8,000, cost base $5,000. What is the capital gain?', '8000 - 5000', '$8,000 − $5,000 = $3,000.', prefix='$', hint='Sale price minus cost.'))
L.guided(num('cgt-discount', 'Held over 12 months, only 50% of a $3,000 gain is counted. How much is that?', f'3000 * {CD} / 100', '$3,000 × 50% = $1,500.', prefix='$', hint='Half of the gain.'))
L.guided(num('cgt-discount', 'Tax on that $1,500 at a 30% marginal rate?', f'1500 * {R3} / 100', '$1,500 × 30% = $450.', prefix='$', hint='Counted gain × marginal rate.'))
L.guided(mcq('cgt-discount', 'What would the tax have been if Tom sold after only 10 months?', ['$900 (full gain taxed at 30%)', ('$450', 'The discount needs more than 12 months.'), ('$0', 'A gain is still taxed.')], 0, '$3,000 × 30% = $900 with no discount.', d=2, hint='No discount if held 12 months or less.'))
L.independent(num('cgt-gain', 'Bought for $12,000 plus $200 costs; sold for $15,500. Gain? (Cost base includes the $200.)', '15500 - (12000 + 200)', '$15,500 − $12,200 = $3,300.', prefix='$', d=2))
L.independent(num('cgt-discount', 'That $3,300 gain was on an asset held 3 years. How much is counted after the discount?', f'3300 * {CD} / 100', '$3,300 × 50% = $1,650.', prefix='$', d=2))
L.independent(num('cgt-discount', 'At a 37% marginal rate, tax on that $1,650?', f"1650 * {F['taxRate4']} / 100", '$1,650 × 37% = $610.50.', prefix='$', tol=1, d=3))
L.independent(num('cgt-loss', 'This year Tom also sold a share at a $1,000 capital loss, in the same year as a $3,000 gain. What is his net capital gain before any discount?', '3000 - 1000', 'The loss cancels part of the gain: $3,000 − $1,000 = $2,000.', prefix='$', d=2))
L.apply('Record your cost base', 'For any investment you own, write down the date you bought it, what you paid and any costs. Keep it with your tax records.', 'Note the **12-month date** for each.')
L.recap('Capital gain = sale price − cost base.', 'Hold over 12 months and only {{cgtDiscount}} of the gain is taxed.', 'Losses cancel gains; your main home is usually exempt.')
L.review(num('cgt-gain', 'Bought for $2,000, sold for $2,900. Gain?', '2900 - 2000', '$2,900 − $2,000 = $900.', prefix='$', d=1))
L.review(tf('cgt-discount', 'True or false: held for 11 months, the gain gets the 50% discount.', False, 'You need to hold the asset more than 12 months.'))
L.review(mcq('cgt-loss', 'What can a capital loss do?', ['Cancel capital gains, now or later', ('Cancel your salary tax', 'It only offsets capital gains.'), ('Nothing', 'Losses are useful for tax.')], 0, 'Unused losses carry forward against later gains.'))
L.review(num('cgt-discount', 'A $2,000 gain, held 18 months. How much is counted after the discount?', '2000 * 0.5', '$2,000 × 50% = $1,000.', prefix='$', d=1))
print(L.write())
