import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASX: Dividends and buy-backs', 'https://www.asx.com.au/'), ('ATO: Imputation system', 'https://www.ato.gov.au/')]
register_concepts({'payout-ratio': 'Dividend payout ratio', 'buyback': 'Share buy-backs', 'return-cash': 'Ways to return cash'})
register_terms({'buy-back': 'When a company uses cash to buy its own shares from investors and cancels them, so fewer shares remain.',
                'payout ratio': 'Dividends divided by net profit: the share of profit paid out to owners.',
                'earnings per share': 'Net profit divided by the number of shares. Buy-backs raise it by reducing the share count.'})

L = Lesson('11.7', 'Dividends and buybacks', 'Compare ways companies return cash to shareholders', sources=SRC)
L.hook(slider('payout-ratio', 'Guess: a company earns **$100m** and pays **$60m** in dividends. What is the [[payout ratio]]?', 0, 100, 5, '60 / 100 * 100', 5, '60%: dividends ÷ net profit.', suffix='%'))
L.tryit(tf('buyback', 'True or false: a [[buy-back]] reduces the number of shares on issue.', True, 'The company buys and cancels its own shares.'))
L.core('Two ways to pay owners', 'A company with spare cash can pay a dividend or buy back shares. Dividends hand cash to every holder, often franked in Australia. A [[buy-back]] reduces the share count, so each remaining share owns a bigger slice of future profit.',
       v_compare(('Dividend', ['Cash to all holders', 'Often franked']), ('Buy-back', ['Fewer shares', 'Higher EPS'])))
L.core('Payout ratio', 'The [[payout ratio]] shows how much profit is paid out. A very high payout leaves little to reinvest or survive a bad year. A low payout can mean growth plans. Compare it with free cash flow, not only profit.',
       v_stat('Dividends ÷ net profit', 'compare with cash flow'))
L.core('Buy-back maths', 'A buy-back lifts [[earnings per share]] because the same profit is spread over fewer shares. It does not create value by itself: it is just another way to return cash. Check the price paid versus the company\'s value.',
       v_steps('Cash used to buy shares', 'Shares cancelled', 'Profit ÷ fewer shares = higher EPS'))
L.example('Worked example: Vega Ltd', 'Vega earns **$50m** with **100m** shares (EPS **$0.50**). It buys back and cancels **10m** shares. New EPS?',
          v_steps('Shares left: 100m − 10m = **90m**', 'EPS: $50m ÷ 90m ≈ **$0.556**', 'Up about 11%, same profit'))
L.guided(num('payout-ratio', 'Net profit $80m, dividends $48m. Payout ratio?', '48 / 80 * 100', '$48m ÷ $80m = 60%.', suffix='%', hint='Dividends ÷ profit.'))
L.guided(num('buyback', 'Profit $30m, 60m shares. EPS?', '30 / 60', '$30m ÷ 60m = $0.50.', prefix='$', hint='Profit ÷ shares.'))
L.guided(num('buyback', 'Same profit after 10m shares are cancelled (50m left). New EPS?', '30 / 50', '$30m ÷ 50m = $0.60.', prefix='$', hint='Divide by the new share count.'))
L.guided(mcq('return-cash', 'A company expects high growth and many projects. Which payout suits it?', ['Low payout, reinvest', ('High payout', 'It would starve growth.')], 0, 'Growth businesses keep cash.', hint='Where is the cash needed?'))
L.independent(num('payout-ratio', 'Net profit $120m, dividends $30m. Payout ratio?', '30 / 120 * 100', '$30m ÷ $120m = 25%.', suffix='%', d=2))
L.independent(num('buyback', 'Profit $90m, 150m shares. EPS?', '90 / 150', '$90m ÷ 150m = $0.60.', prefix='$', d=2))
L.independent(num('buyback', 'After a buy-back leaves 120m shares at the same profit. New EPS?', '90 / 120', '$90m ÷ 120m = $0.75.', prefix='$', d=2))
L.apply('Find the payout', 'Pick an ASX company. Find its dividends and net profit.', 'Write its payout ratio.')
L.recap('Companies return cash by dividends or buy-backs.', 'Payout ratio is dividends ÷ profit.', 'Buy-backs lift EPS but do not create value alone.')
L.review(num('payout-ratio', 'Profit $40m, dividends $10m. Payout?', '10 / 40 * 100', '$10m ÷ $40m = 25%.', suffix='%', d=1))
L.review(tf('payout-ratio', 'True or false: a payout ratio over 100% is sustainable forever.', False, 'It pays out more than it earns.'))
L.review(blank('buyback', 'A buy-back reduces the number of ___.', ['shares', 'dividends'], 0, 'Shares on issue.'))
L.review(mcq('return-cash', 'Which can lift earnings per share?', ['A buy-back', ('A bigger audit', 'No.'), ('New shares', 'It lowers EPS.')], 0, 'Fewer shares share the profit.'))
print(L.write())
