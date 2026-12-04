import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('AASB 107: Statement of cash flows', 'https://www.aasb.gov.au/'), ('ASX: Reading company reports', 'https://www.asx.com.au/')]
register_concepts({'cash-flow-statement': 'The cash flow statement', 'cf-categories': 'Operating, investing, financing', 'free-cash': 'Free cash flow basics'})
register_terms({'operating cash flow': 'Cash a business generates from its normal day-to-day activities.',
                'investing cash flow': 'Cash spent on or received from long-term assets, such as buying equipment or selling a building.',
                'financing cash flow': 'Cash from or to lenders and owners: borrowing, repaying debt, issuing shares, paying dividends.',
                'free cash flow': 'Operating cash flow minus the spending needed to maintain and grow the business\'s assets.'})

L = Lesson('10.5', 'The cash flow statement', 'Tell operating, investing and financing cash flow apart', sources=SRC)
L.hook(mcq('cash-flow-statement', 'Guess: a company buys a $500,000 machine for cash. Which cash flow category is that?', ['Investing', ('Operating', 'Day-to-day running is operating.'), ('Financing', 'That is for debt and owners.')], 0, 'Buying long-term assets is [[investing cash flow]].'))
L.tryit(tf('cash-flow-statement', 'True or false: the cash flow statement shows actual cash moving in and out.', True, 'Unlike profit, it follows cash.'))
L.core('Cash, not profit', 'The cash flow statement tracks the actual cash that came in and went out over a period. It has three parts: [[operating cash flow]], [[investing cash flow]] and [[financing cash flow]]. It shows whether a business really generates cash.',
       v_steps('Operating: day-to-day', 'Investing: long-term assets', 'Financing: debt and owners'))
L.core('The three sections', '**Operating**: cash from customers minus cash paid for costs. **Investing**: buying or selling equipment, property or businesses. **Financing**: borrowing or repaying loans, issuing shares, paying dividends. They add up to the change in cash.',
       v_compare(('Out of cash', ['Buy equipment', 'Repay a loan', 'Pay a dividend']), ('Into cash', ['Customers pay', 'Borrow money', 'Sell shares'])))
L.core('Free cash flow', '[[Free cash flow]] is operating cash flow minus what the business must spend on assets to keep going. It shows the cash left for owners and lenders. Many investors favour it over profit because it is harder to flatter.',
       v_stat('Operating cash − asset spend', '= free cash flow'))
L.example('Worked example: Kay\'s workshop', 'Operating cash flow **+$90,000**. She buys **$60,000** of equipment and borrows **$20,000**, paying **$10,000** in dividends. What is each section, and the change in cash?',
          v_steps('Operating **+$90,000**', 'Investing **−$60,000**', 'Financing +20,000 − 10,000 = **+$10,000**; net change **+$40,000**'))
L.guided(num('cf-categories', 'Operating +$120,000, investing −$80,000, financing +$15,000. Net change in cash?', '120000 - 80000 + 15000', '$120,000 − $80,000 + $15,000 = $55,000.', prefix='$', hint='Add the three sections.'))
L.guided(num('free-cash', 'Operating cash flow $200,000, spending on assets $70,000. Free cash flow?', '200000 - 70000', '$200,000 − $70,000 = $130,000.', prefix='$', hint='Subtract.'))
L.guided(mcq('cf-categories', 'A company repays a bank loan. Which section?', ['Financing', ('Operating', 'It is about funding.')], 0, 'Debt repayment is financing.', hint='Lenders and owners.'))
L.guided(tf('cf-categories', 'True or false: paying a dividend is an operating cash flow.', False, 'It is financing.', hint='Owners or day-to-day?'))
L.independent(num('cf-categories', 'Operating +$75,000, investing −$100,000, financing +$40,000. Net change in cash?', '75000 - 100000 + 40000', '$75,000 − $100,000 + $40,000 = $15,000.', prefix='$', d=2))
L.independent(num('free-cash', 'Operating cash flow $310,000, spending on assets $95,000. Free cash flow?', '310000 - 95000', '$310,000 − $95,000 = $215,000.', prefix='$', d=2))
L.independent(sort('cf-categories', 'Which section?', ['Operating', 'Investing or financing'], [('Customers pay invoices', 0), ('Staff wages paid', 0), ('Buy a new truck', 1), ('Borrow from the bank', 1)], 'Day-to-day is operating. Long-term assets and funding are the others.', d=2))
L.apply('Check the cash', 'Open a real cash flow statement. Find operating cash flow and net profit for the same year.', 'Write which is bigger.')
L.recap('Cash flow follows cash, not profit.', 'Three sections: operating, investing, financing.', 'Free cash flow is cash left after asset spending.')
L.review(num('cf-categories', 'Operating +$50,000, investing −$30,000, financing −$5,000. Net change?', '50000 - 30000 - 5000', '$50,000 − $30,000 − $5,000 = $15,000.', prefix='$', d=1))
L.review(tf('cash-flow-statement', 'True or false: profit and operating cash flow are always equal.', False, 'Timing and non-cash items differ.'))
L.review(blank('cf-categories', 'Borrowing money is a ___ cash flow.', ['financing', 'operating'], 0, 'Financing.'))
L.review(mcq('free-cash', 'Free cash flow is…', ['Operating cash minus asset spending', ('Revenue minus costs', 'That is profit.'), ('Cash at the bank', 'No.')], 0, 'Cash left over.'))
print(L.write())
