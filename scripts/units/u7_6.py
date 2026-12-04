import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Bonds', 'https://moneysmart.gov.au/'), ('RBA: Government bonds', 'https://www.rba.gov.au/')]
register_concepts({'bond-basics': 'What a bond is', 'bond-price-rate': 'Bond prices and interest rates', 'bond-risk': 'Bond risks'})
register_terms({'bond': 'A loan you make to a government or company. They pay regular interest (the coupon) and return the face value at maturity.',
                'coupon': 'The fixed interest a bond pays each year, as a percentage of its face value.',
                'maturity': 'The date a bond ends and the issuer repays the face value.',
                'face value': 'The amount a bond repays at maturity.'})

L = Lesson('7.6', 'Bonds', 'Explain coupon, maturity and why bond prices fall when interest rates rise', sources=SRC)
L.hook(slider('bond-basics', 'Guess: a **$1,000** [[bond]] pays a **4%** [[coupon]]. How many dollars of interest a year?', 0, 100, 5, '1000 * 0.04', 5, '$40 a year: 4% of the [[face value]].', prefix='$'))
L.tryit(tf('bond-basics', 'True or false: when you buy a [[bond]] you are lending money.', True, 'You lend to the issuer, who pays you interest and repays you at [[maturity]].'))
L.core('A loan you can trade', 'A [[bond]] is an IOU. You lend $1,000 to a government or company. They pay a [[coupon]] each year, then return the [[face value]] at [[maturity]]. Governments and big companies issue bonds. Safer issuers pay lower coupons.',
       v_steps('You lend $1,000', 'Coupon paid each year', 'Face value back at maturity'))
L.core('Why prices move', 'Bonds trade before maturity, and their price moves opposite to interest rates. If new bonds pay 6%, your old 4% bond looks worse, so its price falls. If rates drop, your 4% bond looks better, so its price rises.',
       v_compare(('Rates rise', ['New bonds pay more', 'Your old bond price falls']), ('Rates fall', ['New bonds pay less', 'Your old bond price rises'])))
L.core('Safer, not risk-free', 'Bonds usually swing less than shares, but they carry risk. The issuer might fail to repay, and prices can fall if rates rise. Longer maturity means bigger price swings. Hold to maturity and you get the face value back if the issuer pays.',
       v_stat('Lower swings than shares', 'not zero risk'))
L.example('Worked example: Noor\'s bond', 'Noor buys a **$1,000** bond with a **5%** coupon, **3 years** to maturity. How much does she collect in total if she holds it?',
          v_steps('Coupon: $1,000 × 5% = **$50** a year', 'Three years: **$150**', 'Plus face value **$1,000** → **$1,150**'))
L.guided(num('bond-basics', 'A $2,000 bond pays a 3% coupon. Yearly interest?', '2000 * 0.03', '3% of $2,000 = $60.', prefix='$', hint='Multiply the face value by the coupon.'))
L.guided(num('bond-basics', 'Coupon of $40 a year for 5 years on a $1,000 bond. Total received including face value?', '40 * 5 + 1000', '$200 interest + $1,000 = $1,200.', prefix='$', hint='Add the face value back at the end.'))
L.guided(mcq('bond-price-rate', 'Interest rates rise. What usually happens to existing bond prices?', ['They fall', ('They rise', 'New bonds now pay more, so old ones look worse.')], 0, 'Prices move opposite to rates.', hint='Would you pay full price for a 4% bond when new ones pay 6%?'))
L.guided(tf('bond-risk', 'True or false: bonds carry no risk at all.', False, 'Issuers can fail and prices can fall.', hint='Think about both risks.'))
L.independent(num('bond-basics', '$5,000 bond, 4.5% coupon. Yearly interest?', '5000 * 0.045', '4.5% of $5,000 = $225.', prefix='$', d=2))
L.independent(num('bond-basics', '$1,000 bond, 6% coupon, 4 years. Total received including face value?', '1000 * 0.06 * 4 + 1000', '$240 interest + $1,000 = $1,240.', prefix='$', d=2))
L.independent(sort('bond-price-rate', 'Which way does the old bond\'s price move?', ['Falls', 'Rises'], [('Interest rates rise', 0), ('Interest rates fall', 1), ('New bonds pay more', 0), ('New bonds pay less', 1)], 'Old bond prices move opposite to rates.', d=2))
L.apply('Find a bond', 'Look up an Australian government bond on the RBA or ASX site. Find its coupon and maturity date.', 'Write the yearly interest on **$1,000**.')
L.recap('A bond is a loan that pays a coupon and returns face value.', 'Prices move opposite to interest rates.', 'Bonds are steadier than shares, not risk-free.')
L.review(num('bond-basics', '$1,000 bond, 3% coupon. Yearly interest?', '1000 * 0.03', '3% of $1,000 = $30.', prefix='$', d=1))
L.review(tf('bond-price-rate', 'True or false: when rates rise, old bond prices rise.', False, 'They fall.'))
L.review(blank('bond-basics', 'A bond pays a regular ___ and repays face value at maturity.', ['coupon', 'dividend'], 0, 'Coupons are the interest payments.'))
L.review(mcq('bond-risk', 'One bond risk is…', ['The issuer fails to repay', ('Franking', 'Not a bond risk.'), ('Brokerage refunds', 'Not a risk.')], 0, 'Default risk is real.'))
print(L.write())
