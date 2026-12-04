import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Working capital management', 'https://www.cfainstitute.org/'), ('ASIC: Insolvency basics', 'https://asic.gov.au/')]
register_concepts({'working-capital': 'Working capital', 'ccc': 'The cash conversion cycle', 'cash-crunch': 'Profitable but out of cash'})
register_terms({'working capital': 'Current assets minus current liabilities: the cash tied up in running the business day to day.',
                'cash conversion cycle': 'Days inventory is held + days customers take to pay − days the business takes to pay suppliers. It shows how long cash is tied up.',
                'insolvent': 'Unable to pay debts as they fall due. A profitable business can still become insolvent if cash runs out.'})

L = Lesson('11.8', 'Working capital', 'Explain the cash conversion cycle and why profitable firms can run out of cash', sources=SRC)
L.hook(mcq('cash-crunch', 'Guess: can a profitable business run out of cash?', ['Yes, if customers pay late and bills fall due', ('No, profit is cash', 'Profit and cash differ.')], 0, 'Timing of cash can sink a profitable firm.'))
L.tryit(tf('working-capital', 'True or false: [[working capital]] is current assets minus current liabilities.', True, 'It measures cash tied up in daily operations.'))
L.core('Cash tied up', 'A business buys stock, sells on credit and pays suppliers later. Between paying out and getting paid, cash is tied up in stock and receivables. That is [[working capital]]. Growing fast ties up more cash, even while profits rise.',
       v_steps('Pay for stock', 'Sell on credit', 'Wait for customers to pay', 'Cash returns'))
L.core('The cycle', 'The [[cash conversion cycle]] = days of stock + days customers take to pay − days the business takes to pay suppliers. A shorter cycle frees cash. A longer one needs more funding. Negotiating faster customer payment or later supplier payment helps.',
       v_stat('Stock + receivable days − payable days', '= cycle in days'))
L.core('How firms fail', 'A firm can show a profit while customers pay late and suppliers want cash now. If it cannot pay bills as they fall due, it is [[insolvent]]. Cash flow forecasts and a buffer matter as much as profit.',
       v_compare(('Healthy', ['Cash arrives before bills', 'Short cycle']), ('Strained', ['Late customers', 'Long cycle'])))
L.example('Worked example: Fresh Foods', 'Fresh Foods holds stock **30 days**, customers pay in **45 days**, and it pays suppliers in **20 days**. What is its cycle?',
          v_steps('Cycle: 30 + 45 − 20 = **55 days**', 'Cash is tied up for 55 days', 'Cutting customer terms by 10 days frees 10 days of cash'))
L.guided(num('ccc', 'Stock 40 days, receivable 30 days, payable 25 days. Cycle?', '40 + 30 - 25', '40 + 30 − 25 = 45 days.', hint='Add, then subtract.'))
L.guided(num('working-capital', 'Current assets $300,000, current liabilities $220,000. Working capital?', '300000 - 220000', '$300,000 − $220,000 = $80,000.', prefix='$', hint='Subtract.'))
L.guided(num('ccc', 'Customers now pay 10 days faster. Cycle was 45. New cycle?', '45 - 10', '45 − 10 = 35 days.', hint='Take off the 10 days.'))
L.guided(mcq('cash-crunch', 'Which change helps cash soonest?', ['Customers paying faster', ('Customers paying slower', 'That ties up more cash.')], 0, 'Faster receipts free cash.', hint='Cash in sooner.'))
L.independent(num('ccc', 'Stock 60 days, receivable 50 days, payable 30 days. Cycle?', '60 + 50 - 30', '60 + 50 − 30 = 80 days.', d=2))
L.independent(num('working-capital', 'Current assets $480,000, current liabilities $510,000. Working capital?', '480000 - 510000', '$480,000 − $510,000 = −$30,000.', prefix='$', d=2))
L.independent(sort('cash-crunch', 'Frees cash or ties up cash?', ['Frees cash', 'Ties up cash'], [('Customers pay faster', 0), ('Suppliers give longer terms', 0), ('Holding more stock', 1), ('Customers pay late', 1)], 'Receipts sooner and payments later free cash.', d=1))
L.apply('Cash check', 'Estimate stock days, customer days and supplier days for a business you know.', 'Write its cash conversion cycle.')
L.recap('Working capital is cash tied up in daily operations.', 'The cycle = stock + receivable − payable days.', 'Profitable firms can still fail on cash.')
L.review(num('ccc', 'Stock 20, receivable 40, payable 30 days. Cycle?', '20 + 40 - 30', '20 + 40 − 30 = 30 days.', d=1))
L.review(tf('cash-crunch', 'True or false: profit guarantees enough cash to pay bills.', False, 'Cash timing can fail.'))
L.review(blank('working-capital', 'Current assets minus current liabilities is ___ capital.', ['working', 'share'], 0, 'Working capital.'))
L.review(mcq('ccc', 'A shorter cash conversion cycle means…', ['Cash returns sooner', ('More cash tied up', 'The reverse.'), ('Higher tax', 'No.')], 0, 'Less funding needed.'))
print(L.write())
