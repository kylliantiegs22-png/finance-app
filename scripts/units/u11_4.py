import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Capital budgeting', 'https://www.cfainstitute.org/'), ('MIT OpenCourseWare: Finance theory', 'https://ocw.mit.edu/')]
register_concepts({'npv': 'Net present value', 'discounting': 'Discounting future cash', 'npv-decision': 'The NPV decision rule'})
register_terms({'npv': 'Net present value: the present value of a project\'s future cash flows minus its upfront cost. Positive means it adds value.',
                'present value': 'What future money is worth today, after discounting for time and risk.',
                'discounting': 'Dividing a future amount by (1 + rate)^years to find what it is worth now.'})

L = Lesson('11.4', 'NPV', 'Decide whether to accept a project using net present value', sources=SRC)
L.hook(slider('discounting', 'Guess: at a 10% discount rate, what is **$1,100** received in one year worth today?', 0, 1500, 50, '1100 / 1.1', 50, '$1,000: $1,100 ÷ 1.10.', prefix='$'))
L.tryit(tf('npv-decision', 'True or false: a positive [[NPV]] means the project earns more than its cost of capital.', True, 'It adds value after funding costs.'))
L.core('Today\'s dollars', 'A dollar tomorrow is worth less than a dollar today, because you could earn a return meanwhile. [[Discounting]] converts future cash into [[present value]]: PV = cash ÷ (1 + rate)^years.',
       v_steps('Future cash', '÷ (1 + rate)^years', '= present value'))
L.core('NPV', '[[NPV]] adds up the present values of all future cash flows, then subtracts the upfront cost. Use the project\'s discount rate, often the WACC. Positive NPV: accept. Negative: reject.',
       v_stat('NPV = Σ PV − cost', 'positive means accept'))
L.core('Why it works', 'NPV tells you the dollars of value a project adds today, after paying for the money it uses. It handles timing and risk. Its weakness is the inputs: forecasts and the discount rate are estimates.',
       v_compare(('Strength', ['Dollar value added', 'Uses time value']), ('Weakness', ['Forecasts are guesses'])))
L.example('Worked example: Priya\'s oven', 'A bakery pays **$10,000** for an oven. It brings **$4,000**, **$5,000** and **$6,000** over three years. The discount rate is **10%**. NPV?',
          v_steps('PV: 4,000 ÷ 1.1 = 3,636; 5,000 ÷ 1.21 = 4,132; 6,000 ÷ 1.331 = 4,508', 'Total PV ≈ **$12,276**', 'NPV = 12,276 − 10,000 ≈ **+$2,276**: accept'))
L.guided(num('discounting', '$2,200 in two years at 10%. Present value?', '2200 / 1.1^2', '$2,200 ÷ 1.21 ≈ $1,818.', prefix='$', tol=1, hint='Divide by 1.1 twice.'))
L.guided(num('discounting', '$5,000 in three years at 8%. Present value (nearest dollar)?', '5000 / 1.08^3', '$5,000 ÷ 1.2597 ≈ $3,969.', prefix='$', tol=2, hint='Divide by 1.08 three times.'))
L.guided(num('npv', 'Cost $1,000. One cash flow of $1,150 in a year, rate 10%. NPV?', '1150 / 1.1 - 1000', '$1,045.45 − $1,000 ≈ $45.', prefix='$', tol=1, hint='Discount first, then subtract the cost.'))
L.guided(mcq('npv-decision', 'A project has NPV −$300. What should the company do?', ['Reject it', ('Accept it', 'Negative NPV destroys value.')], 0, 'It earns less than its cost of capital.', hint='Sign of NPV.'))
L.independent(num('discounting', '$6,600 in 2 years at 10%. Present value (nearest dollar)?', '6600 / 1.1^2', '$6,600 ÷ 1.21 ≈ $5,455.', prefix='$', tol=1, d=3))
L.independent(num('npv', 'Cost $5,000. Cash flows $2,200 and $3,630 in years 1 and 2. Rate 10%. NPV?', '2200 / 1.1 + 3630 / 1.1^2 - 5000', '$2,000 + $3,000 − $5,000 = $0.', prefix='$', tol=1, d=3))
L.independent(sort('npv-decision', 'Accept or reject?', ['Accept', 'Reject'], [('NPV +$1,200', 0), ('NPV +$50', 0), ('NPV −$400', 1), ('NPV −$10', 1)], 'Positive adds value; negative destroys it.', d=1))
L.apply('Run an NPV', 'Pick a purchase that would bring in cash (tools, equipment). Estimate three years of cash and a rate.', 'Write the NPV.')
L.recap('Money today beats money later.', 'NPV = present value of inflows minus cost.', 'Positive NPV: accept.')
L.review(num('discounting', '$1,210 in 2 years at 10%. Present value?', '1210 / 1.1^2', '$1,210 ÷ 1.21 = $1,000.', prefix='$', d=1))
L.review(tf('npv-decision', 'True or false: negative NPV means accept.', False, 'Negative NPV destroys value.'))
L.review(blank('discounting', 'Converting future cash into today\'s value is ___.', ['discounting', 'compounding'], 0, 'Discounting.'))
L.review(mcq('npv', 'NPV subtracts…', ['The upfront cost', ('Revenue', 'No.'), ('Dividends', 'No.')], 0, 'Present value of inflows minus cost.'))
print(L.write())
