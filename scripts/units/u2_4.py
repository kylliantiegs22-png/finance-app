import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *

register_concepts({'inflation': 'Inflation and buying power', 'real-return': 'Real return', 'buying-power': 'Buying power over time'})
register_terms({'cpi': 'Consumer Price Index: the ABS measure of how the price of a typical household basket of goods and services changes over time.',
                'inflation': 'A general rise in prices over time, which means each dollar buys less than it used to.'})

L = Lesson('2.4', 'Inflation and real returns', 'Convert a nominal return into a real return using CPI',
           sources=[('RBA: About monetary policy', 'https://www.rba.gov.au/monetary-policy/about.html'),
                    ('ABS: Consumer Price Index, Australia', 'https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/latest-release')])

L.hook(slider('buying-power', 'A basket of groceries costs **$100** today. If prices rise 3% a year, guess what it costs in **10 years**.', 100, 200, 5, '100 * 1.03^10', 5,
              'About $134. Prices compound like interest, so 3% a year adds up to a third more over a decade.', prefix='$'))
L.tryit(tf('real-return', 'True or false: if your savings earn 3% and prices rise 3%, you can buy more than before.', False,
           'Your balance grew 3%, but so did prices. Your buying power stayed flat, so your real return was about 0%.', d=2))
L.core('What inflation does', '[[Inflation]] is prices rising over time. The ABS tracks it with the [[CPI]]. The RBA aims to keep it around {{rbaInflationTarget}} a year. At that pace, a dollar quietly buys less every year, so money that just sits still loses ground.',
       v_stat('{{rbaInflationTarget}}', 'RBA inflation target, per year'))
L.core('Nominal vs real returns', 'A **nominal** return is the number on your statement. A **real** return is what is left after prices rise. Real = (1 + nominal) ÷ (1 + inflation) − 1. As a quick estimate, just subtract: **nominal − inflation**.',
       v_steps('Nominal 5%, inflation 3%', 'Quick: 5 − 3 = **about 2%**', 'Exact: 1.05 ÷ 1.03 − 1 = **1.94%**'))
L.core('Why cash needs a rate', 'Cash that earns 0% while prices rise 3% shrinks in buying power each year. $1,000 buys what only about **$744** buys today after 10 years. Savings only grow your real wealth when the interest rate beats inflation.',
       v_stat('$1,000 → $744', 'buying power after 10 years at 3% inflation, with no interest'))
L.example('Worked example: Mei\'s savings', 'Mei, a single parent, keeps **$10,000** in a savings account paying 4.5%. Inflation this year is 3.5%. Did her buying power really grow 4.5%?',
          v_steps('Quick: 4.5 − 3.5 = **1%**', 'Exact: 1.045 ÷ 1.035 − 1 = **0.97%**', 'Real gain ≈ $97, not $450. These rates are only an example'))
L.guided(num('real-return', 'Estimate the real return when a fund earns 5% and inflation is 3%. Use nominal − inflation.', '5 - 3', '5% − 3% = about 2% in real terms.', suffix='%', hint='Subtract inflation from the nominal return.'))
L.guided(num('real-return', 'Exact real return on 6% with 2.5% inflation, to one decimal?', '(1.06 / 1.025 - 1) * 100', '1.06 ÷ 1.025 = 1.0341, so about 3.4%.', suffix='%', tol=0.1, d=3, hint='Divide 1.06 by 1.025, then take off 1.'))
L.guided(mcq('real-return', 'A term deposit pays 2% while inflation runs at 3%. What happened to buying power?',
             ['It fell by about 1%', ('It rose by 2%', 'That is the nominal rate, not the real one.'), ('It stayed the same', 'Prices rose faster than the interest.')], 0,
             'Real return ≈ 2% − 3% = −1%. The balance grew, but it buys less.', d=2, hint='Compare the rate with the rise in prices.'))
L.guided(num('inflation', 'A $50 grocery shop rises 4% in a year. What does it cost now?', '50 * 1.04', '$50 × 1.04 = $52.', prefix='$', hint='Multiply by 1 plus the inflation rate.'))
L.independent(num('buying-power', 'You leave $1,000 in a 0% account. With 3% inflation, what is its buying power in today\'s dollars after 10 years, to the nearest dollar?', '1000 / 1.03^10', '$1,000 ÷ 1.03^10 ≈ $744.', prefix='$', tol=1, d=3))
L.independent(num('real-return', 'Quick estimate: nominal return 7%, inflation 3%. Real return?', '7 - 3', 'About 4% a year in real terms.', suffix='%'))
L.independent(num('real-return', 'Exact real return for 7% nominal and 3% inflation, to one decimal?', '(1.07 / 1.03 - 1) * 100', '1.07 ÷ 1.03 = 1.0388, so about 3.9%. The quick method gives 4%.', suffix='%', tol=0.1, d=3))
L.apply('Check your own savings', 'Look up the interest rate on a savings account you or your family use, then check the latest annual CPI figure at abs.gov.au.', 'Work out your **real** return.')
L.recap('Inflation shrinks what each dollar can buy.', 'Real return ≈ nominal return − inflation.', 'Cash only grows buying power if it beats inflation.')
L.review(num('real-return', 'Estimate the real return: 4% nominal, 2.5% inflation.', '4 - 2.5', 'About 1.5% a year.', suffix='%'))
L.review(num('inflation', 'A $20 item rises 5% in price. What does it cost now?', '20 * 1.05', '$20 × 1.05 = $21.', prefix='$'))
L.review(tf('buying-power', 'True or false: money in a 0% account keeps its buying power when prices rise.', False, 'Prices rise, so each dollar buys less. A 0% balance loses buying power.'))
L.review(mcq('inflation', 'Which Australian body measures inflation with the CPI?', ['The ABS', ('The ATO', 'The ATO runs tax and super.'), ('ASIC', 'ASIC regulates financial firms.')], 0, 'The Australian Bureau of Statistics publishes the CPI.'))
print(L.write())
