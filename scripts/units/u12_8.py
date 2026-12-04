import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASX: Company announcements and annual reports', 'https://www.asx.com.au/'), ('CFA Institute: Equity valuation', 'https://www.cfainstitute.org/')]
register_concepts({'capstone-read': 'Reading the company', 'capstone-multiple': 'Checking the multiples', 'capstone-dcf': 'A short DCF', 'capstone-view': 'Forming a view'})

L = Lesson('12.8', 'Capstone', 'Value a company end to end and write a one-paragraph investment view', sources=SRC, minutes=8)
L.hook(mcq('capstone-view', 'Guess: after all the maths, what should your valuation end with?', ['A clear view with reasons and a price you would pay', ('A single exact number', 'Valuation is a range, not a point.')], 0, 'Numbers support a view. They do not replace it.'))
L.tryit(tf('capstone-read', 'True or false: you should read the statements before you build the model.', True, 'The model is only as good as the facts under it.'))
L.core('The plan', 'We value a made-up company, **Harbour Foods Ltd**, in five steps, then you repeat them for a real ASX company.',
       v_steps('1. Read the statements', '2. Check the multiples', '3. Run a short DCF', '4. Compare with price', '5. Write the view'))
L.core('Read and compare', 'Harbour Foods: net profit **$70m**, **100m** shares (EPS **$0.70**), price **$12**. EBIT **$120m**, net debt **$200m**. Similar companies trade on a P/E of about **15**. Free cash flow is forecast at **$80m** then **$88m**.',
       v_stat('Price $12, EPS $0.70', 'peers at P/E 15'))
L.core('The DCF settings', 'Use WACC **9%** and terminal growth **3%** (an assumption, not a fact). Terminal value = last FCF × 1.03 ÷ 0.06. Discount both years and the terminal value at 9%. Then subtract net debt and divide by **100m** shares.',
       v_steps('Discount two years of FCF', 'Add discounted terminal value', 'Less net debt', '÷ shares'))
L.example('Worked example: the verdict', 'DCF gives about **$12.19** a share. The price is **$12**. The margin of safety is only about **1.6%**. Peers imply **$10.50** (15 × $0.70).',
          v_steps('DCF ≈ **$12.19**; peers ≈ **$10.50**', 'Price $12 sits between them', 'View: fairly priced, no margin of safety'))
L.guided(num('capstone-multiple', 'Price $12, EPS $0.70. P/E? (1 decimal place)', '12 / 0.7', '$12 ÷ $0.70 ≈ 17.1.', tol=0.1, hint='Price ÷ EPS.'))
L.guided(num('capstone-multiple', 'Peers trade on a P/E of 15. Implied price for Harbour Foods?', '15 * 0.7', '15 × $0.70 = $10.50.', prefix='$', tol=0.01, hint='Peer P/E × EPS.'))
L.guided(num('capstone-dcf', 'Year-1 FCF $80m at 9%. Present value (nearest $0.1m)?', '80 / 1.09', '$80m ÷ 1.09 ≈ $73.4m.', prefix='$', suffix='m', tol=0.1, hint='Divide by 1.09.'))
L.guided(num('capstone-dcf', 'Terminal value from year-2 FCF $88m, growth 3%, WACC 9%?', '88 * 1.03 / 0.06', '$88m × 1.03 ÷ 0.06 ≈ $1,511m.', prefix='$', suffix='m', tol=1, hint='FCF × 1.03 ÷ 0.06.'))
L.independent(num('capstone-dcf', 'Enterprise value is about $1,419m, net debt $200m, 100m shares. Value per share?', '(1419 - 200) / 100', '$1,219m ÷ 100m ≈ $12.19.', prefix='$', tol=0.01, d=3))
L.independent(num('capstone-view', 'Value $12.19, price $12. Margin of safety (percent of value)?', '(12.19 - 12) / 12.19 * 100', '$0.19 ÷ $12.19 ≈ 1.6%.', suffix='%', tol=0.1, d=3))
L.independent(mcq('capstone-view', 'Which view best fits the numbers?', ['Roughly fairly priced: wait for a lower price', ('Strong buy: big margin of safety', 'The margin is only about 1.6%.'), ('Sell: wildly overvalued', 'DCF is near the price.')], 0, 'No cushion, so patience is sensible.', d=2))
L.independent(order('capstone-view', 'Order the one-paragraph view.', ['State what the company does', 'Give your value range and why', 'Compare with the price', 'Say what would change your mind'], 'A good view is short and testable.', d=2))
L.apply('Your capstone', 'Pick a real ASX company you know. Read its latest annual report, then repeat the five steps with your own assumptions.', 'Write your one-paragraph view: value range, price, what would change your mind.')
L.recap('Read, compare, discount, then decide.', 'Value is a range with assumptions you can name.', 'A view needs reasons and a price.')
L.review(num('capstone-multiple', 'Price $30, EPS $2.50. P/E?', '30 / 2.5', '$30 ÷ $2.50 = 12.', d=1))
L.review(tf('capstone-view', 'True or false: a DCF gives one certain number.', False, 'It depends on assumptions, so use a range.'))
L.review(blank('capstone-dcf', 'Subtract net debt from enterprise value to get ___ value.', ['equity', 'asset'], 0, 'Equity value belongs to shareholders.'))
L.review(mcq('capstone-read', 'Why read the statements first?', ['The model is only as good as the facts under it', ('It is required by law', 'Not required.'), ('To skip the maths', 'No.')], 0, 'Good inputs, better answers.'))
print(L.write())
