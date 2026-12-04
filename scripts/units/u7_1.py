import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASX: Learn about shares', 'https://www.asx.com.au/investors/learn-about-our-investment-solutions'), ('ASIC Moneysmart: Shares', 'https://moneysmart.gov.au/')]
register_concepts({'share-ownership': 'What owning a share means', 'market-cap': 'Market value of a company', 'price-setting': 'How share prices are set'})
register_terms({'share': 'A small slice of ownership in a company. Shareholders may get dividends and a vote, and the share price moves with buyers and sellers.',
                'market capitalisation': 'A company\'s total market value: share price multiplied by the number of shares on issue.',
                'dividend': 'A payment a company may make to shareholders out of its profits. It is not guaranteed.'})

L = Lesson('7.1', 'What a share is', 'Explain ownership, voting and how share prices are set', sources=SRC)
L.hook(slider('market-cap', 'Guess: a company has **2 million shares** trading at **$5** each. What is the whole company worth on the market?', 0, 20000000, 1000000, '2000000 * 5', 1500000,
              '$10 million. Price × number of shares gives the [[market capitalisation]], what the market says the whole company is worth.', prefix='$'))
L.tryit(tf('share-ownership', 'True or false: owning a [[share]] makes you a part-owner of the company.', True,
           'A share is a slice of ownership. A small one, but real: it can carry a vote and a claim on a share of profits.'))
L.core('A slice of a business', 'A [[share]] is a small piece of ownership. You may receive a [[dividend]] if the company pays one, vote on things like electing directors, and gain if its value grows. Lenders are paid first, so you carry more risk.',
       v_steps('Ownership slice', 'Possible dividends', 'A vote at meetings', 'Paid after lenders'))
L.core('Prices come from buyers and sellers', 'No one sets a share price. It is whatever buyers and sellers agree on right now. News and expectations about profits move it: if more people want to buy than sell, the price rises. Prices can swing a lot in a day, even if the business has not changed.',
       v_compare(('More buyers', ['Price rises']), ('More sellers', ['Price falls'])))
L.core('Price is not value', 'A $5 share is not "cheaper" than a $50 share, since what matters is the whole company\'s value. Compare [[market capitalisation]], earnings and growth, not the price tag. Part of this course (Unit 12) is about telling price from value.',
       v_stat('Price × shares = market value', 'a $5 share can be worth more than a $50 one'))
L.example('Worked example: Leo\'s slice', 'Leo owns **200 shares** of a company with **2,000,000** shares on issue, trading at **$5**. What share of the company does he own, and what are his shares worth?',
          v_steps('Ownership: 200 ÷ 2,000,000 = **0.01%**', 'Value: 200 × $5 = **$1,000**', 'Company value: 2,000,000 × $5 = **$10 million**'))
L.guided(num('market-cap', 'A company has 3,000,000 shares at $4. Market value?', '3000000 * 4', '3,000,000 × $4 = $12,000,000.', prefix='$', hint='Shares × price.'))
L.guided(num('share-ownership', 'Leo owns 200 of 2,000,000 shares. What percentage of the company?', '200 / 2000000 * 100', '200 ÷ 2,000,000 = 0.01%.', suffix='%', tol=0.001, hint='Divide his shares by all shares, then × 100.'))
L.guided(mcq('price-setting', 'What sets a share\'s price from moment to moment?', ['Buyers and sellers agreeing a price', ('The company\'s CEO', 'Companies do not set trading prices.'), ('The government', 'Not directly.')], 0, 'Supply and demand in the market sets the price.', hint='Who is trading?'))
L.guided(tf('price-setting', 'True or false: a share priced at $5 is always cheaper, in value terms, than one priced at $50.', False, 'The company\'s total value and earnings matter, not the price tag.', hint='Think market capitalisation.'))
L.independent(num('market-cap', 'A company has 10,000,000 shares at $2.50. Market value?', '10000000 * 2.5', '10,000,000 × $2.50 = $25,000,000.', prefix='$', d=2))
L.independent(num('share-ownership', 'Priya owns 500 shares at $8. What is her holding worth?', '500 * 8', '500 × $8 = $4,000.', prefix='$'))
L.independent(num('price-setting', 'A share rises from $4.00 to $4.40. What is the percentage rise?', '(4.4 - 4) / 4 * 100', '$0.40 ÷ $4.00 = 10%.', suffix='%', d=2))
L.apply('Look one up', 'Pick a company you know. Find its share price and number of shares on issue (on the ASX website or your broker\'s app). Multiply them.', 'Write its **market value**.')
L.recap('A share is a slice of ownership in a company.', 'Buyers and sellers set the price.', 'Price is not the same as value.')
L.review(num('market-cap', '1,000,000 shares at $6. Market value?', '1000000 * 6', '1,000,000 × $6 = $6,000,000.', prefix='$', d=1))
L.review(tf('share-ownership', 'True or false: shareholders are paid before the company\'s lenders.', False, 'Lenders come first, so shareholders carry more risk.'))
L.review(blank('price-setting', 'Share prices move with buyers and ___.', ['sellers', 'regulators'], 0, 'Supply and demand set prices.'))
L.review(mcq('share-ownership', 'A dividend is…', ['A payment from profits to shareholders', ('A fee', 'It is paid to you.'), ('A tax', 'Not a tax.')], 0, 'Dividends are not guaranteed.'))
print(L.write())
