import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Cost of capital', 'https://www.cfainstitute.org/'), ('RBA: Table F2 Capital market yields', 'https://www.rba.gov.au/statistics/tables/')]
register_concepts({'cost-of-debt': 'Cost of debt after tax', 'cost-of-equity': 'Cost of equity', 'wacc': 'Weighted average cost of capital'})
register_terms({'wacc': 'Weighted average cost of capital: the blended cost of a company\'s debt and equity, weighted by how much of each it uses.',
                'cost of debt': 'The interest rate a company pays on borrowing. Interest is tax-deductible, so the after-tax cost is lower.',
                'cost of equity': 'The return shareholders expect for the risk of owning the company.',
                'hurdle rate': 'The minimum return a project must beat to be worth doing, often the WACC.'})

L = Lesson('11.2', 'Cost of capital', 'Explain cost of debt, cost of equity and WACC', sources=SRC)
L.hook(slider('wacc', 'Guess: debt costs 6% and equity costs 10%. A business is funded half by each. What is the blended cost?', 0, 15, 1, '0.5 * 6 + 0.5 * 10', 0.5, '8%: the weighted average of 6% and 10%.', suffix='%'))
L.tryit(tf('cost-of-debt', 'True or false: interest is tax-deductible, so debt costs less after tax.', True, 'The tax saving lowers the after-tax cost of debt.'))
L.core('Money has a price', 'Funding is never free. Lenders want interest ([[cost of debt]]). Shareholders want a return that compensates their risk ([[cost of equity]]). A project only creates value if it earns more than the cost of the money that funded it.',
       v_stat('Return must beat cost', 'of the funding'))
L.core('After-tax debt', 'Interest reduces taxable profit, so debt\'s real cost is lower. After-tax cost of debt = interest rate × (1 − tax rate). At {{companyTaxRate}} tax, a 7% loan costs 7% × 0.70 = 4.9% after tax.',
       v_steps('Interest rate', '× (1 − tax rate)', '= after-tax cost'))
L.core('Blend: WACC', '[[WACC]] is the weighted average of the after-tax cost of debt and the cost of equity, using the proportions of each. It works as the [[hurdle rate]]: projects must beat it to add value.',
       v_compare(('Debt', ['Cheaper, after tax']), ('Equity', ['Dearer, more risk'])))
L.example('Worked example: Delta Ltd', 'Delta is **40%** debt at **7%** and **60%** equity costing **11%**. Tax is **30%**. Find the after-tax cost of debt and WACC.',
          v_steps('After-tax debt: 7% × 0.7 = **4.9%**', 'Weights: 0.4 × 4.9 + 0.6 × 11', '= 1.96 + 6.6 = **8.56%**'))
L.guided(num('cost-of-debt', 'Loan rate 8%, tax 30%. After-tax cost of debt?', '8 * (1 - 0.3)', '8% × 0.70 = 5.6%.', suffix='%', tol=0.01, hint='Multiply by 0.70.'))
L.guided(num('wacc', '50% debt at 5% after tax, 50% equity at 9%. WACC?', '0.5 * 5 + 0.5 * 9', '2.5 + 4.5 = 7%.', suffix='%', hint='Weighted average.'))
L.guided(num('wacc', '30% debt at 4% after tax, 70% equity at 10%. WACC?', '0.3 * 4 + 0.7 * 10', '1.2 + 7 = 8.2%.', suffix='%', tol=0.01, hint='Weights times costs.'))
L.guided(mcq('wacc', 'A project returns 7% and WACC is 8.5%. Does it add value?', ['No, it earns less than its funding cost', ('Yes, any profit is good', 'It must beat the cost of capital.')], 0, 'Return must beat WACC.', hint='Compare with the hurdle.'))
L.independent(num('cost-of-debt', 'Loan rate 6.5%, tax 30%. After-tax cost of debt?', '6.5 * 0.7', '6.5% × 0.70 = 4.55%.', suffix='%', tol=0.01, d=2))
L.independent(num('wacc', '25% debt at 4.2% after tax, 75% equity at 9.6%. WACC?', '0.25 * 4.2 + 0.75 * 9.6', '1.05 + 7.2 = 8.25%.', suffix='%', tol=0.01, d=3))
L.independent(sort('wacc', 'Cheaper or dearer than equity?', ['Cheaper', 'Dearer'], [('Debt after tax', 0), ('Safer lender claim', 0), ('Equity cost', 1), ('Residual owner claim', 1)], 'Debt is paid first, so it is cheaper.', d=2))
L.apply('Estimate yours', 'Pick a company and guess its debt and equity split and costs.', 'Write its approximate WACC.')
L.recap('Funding has a cost, and returns must beat it.', 'Debt is cheaper after tax.', 'WACC blends the two by their weights.')
L.review(num('cost-of-debt', '5% loan, 30% tax. After-tax cost?', '5 * 0.7', '5% × 0.70 = 3.5%.', suffix='%', tol=0.01, d=1))
L.review(tf('wacc', 'True or false: WACC is a weighted average.', True, 'Weighted by debt and equity proportions.'))
L.review(blank('cost-of-debt', 'The return shareholders expect is the cost of ___.', ['equity', 'debt'], 0, 'Cost of equity.'))
L.review(mcq('wacc', 'WACC is often used as the…', ['Hurdle rate', ('Dividend', 'No.'), ('Tax rate', 'No.')], 0, 'Projects must beat it.'))
print(L.write())
