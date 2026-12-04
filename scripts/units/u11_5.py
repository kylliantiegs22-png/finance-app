import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Capital budgeting', 'https://www.cfainstitute.org/'), ('MIT OpenCourseWare: Finance theory', 'https://ocw.mit.edu/')]
register_concepts({'irr': 'Internal rate of return', 'payback': 'Payback period', 'irr-limits': 'When IRR and payback mislead'})
register_terms({'irr': 'Internal rate of return: the discount rate that makes a project\'s NPV zero. If it beats the cost of capital, the project adds value.',
                'payback period': 'How long it takes for a project\'s cash flows to repay the upfront cost. It ignores cash after payback and the time value of money.'})

L = Lesson('11.5', 'IRR and payback', 'Calculate IRR and payback and know when they mislead', sources=SRC)
L.hook(slider('irr', 'Guess: you pay **$1,000** and get **$1,100** back in a year. What is the return?', 0, 30, 1, '(1100 / 1000 - 1) * 100', 1, '10%: that is the [[IRR]] of this simple project.', suffix='%'))
L.tryit(tf('payback', 'True or false: [[payback period]] counts cash flows after the cost is recovered.', False, 'It stops once the cost is repaid.'))
L.core('IRR', '[[IRR]] is the single rate that makes a project\'s NPV equal zero. It is the project\'s own annual return. Accept if the IRR is above the cost of capital. For a simple one-payment case: IRR = (payoff ÷ cost)^(1/years) − 1.',
       v_steps('Find the rate where NPV = 0', 'Compare with the cost of capital', 'Above it → accept'))
L.core('Payback', '[[Payback period]] is how many years until the cash flows repay the cost. It is simple and shows liquidity risk. But it ignores timing within the period, ignores cash after payback and ignores the cost of capital.',
       v_stat('Cost ÷ yearly cash', 'rough years to recover'))
L.core('When they mislead', 'IRR can mislead on projects of different size and when cash flows change sign more than once (several IRRs). Payback favours quick, small projects over valuable long ones. NPV is the more reliable guide: use IRR and payback as quick checks.',
       v_compare(('IRR/payback', ['Quick, intuitive', 'Can mislead']), ('NPV', ['Dollar value added', 'Preferred check'])))
L.example('Worked example: Cam\'s van', 'A van costs **$30,000** and brings in **$10,000** a year for five years. What is the payback, and is the IRR above a **9%** hurdle?',
          v_steps('Payback: $30,000 ÷ $10,000 = **3 years**', 'Total cash $50,000 over 5 years', 'IRR ≈ **20%**: above 9%, accept'))
L.guided(num('payback', 'Cost $24,000, yearly cash $6,000. Payback in years?', '24000 / 6000', '$24,000 ÷ $6,000 = 4 years.', hint='Cost ÷ yearly cash.'))
L.guided(num('irr', 'Pay $1,000, get $1,210 in two years. IRR? (percent)', '(1210 / 1000)^0.5 * 100 - 100', '1.21^(1/2) − 1 = 10%.', suffix='%', tol=0.05, hint='Take the square root of 1.21.'))
L.guided(num('irr', 'Pay $2,000, get $2,200 in one year. IRR?', '(2200 / 2000 - 1) * 100', '$2,200 ÷ $2,000 − 1 = 10%.', suffix='%', hint='Gain ÷ cost.'))
L.guided(mcq('irr-limits', 'Project A pays back in 2 years but has low total return. Project B pays back in 4 years with far more total value. Payback favours…', ['Project A', ('Project B', 'Payback ignores value after payback.')], 0, 'It misses later cash.', hint='Which repays sooner?'))
L.independent(num('payback', 'Cost $45,000, yearly cash $9,000. Payback in years?', '45000 / 9000', '$45,000 ÷ $9,000 = 5 years.', d=2))
L.independent(num('irr', 'Pay $5,000, get $5,750 in a year. IRR?', '(5750 / 5000 - 1) * 100', '$5,750 ÷ $5,000 − 1 = 15%.', suffix='%', d=2))
L.independent(sort('irr', 'Accept or reject at a 10% hurdle?', ['Accept', 'Reject'], [('IRR 14%', 0), ('IRR 11%', 0), ('IRR 8%', 1), ('IRR 5%', 1)], 'Accept if IRR beats the hurdle.', d=1))
L.apply('Rate a project', 'Pick a small purchase that returns cash. Work out payback and a rough yearly return.', 'Write both.')
L.recap('IRR is the rate that makes NPV zero.', 'Payback ignores value after recovery.', 'NPV is the safer decision rule.')
L.review(num('payback', 'Cost $12,000, yearly cash $4,000. Payback?', '12000 / 4000', '$12,000 ÷ $4,000 = 3 years.', d=1))
L.review(tf('irr', 'True or false: accept a project when its IRR is above the cost of capital.', True, 'It earns more than it costs.'))
L.review(blank('payback', 'Payback ignores cash flows ___ the cost is recovered.', ['after', 'before'], 0, 'It stops at recovery.'))
L.review(mcq('irr-limits', 'Which is generally the safer decision rule?', ['NPV', ('Payback alone', 'It ignores value after payback.'), ('Gut feel', 'No.')], 0, 'NPV measures value added.'))
print(L.write())
