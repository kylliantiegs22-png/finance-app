import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Free cash flow valuation', 'https://www.cfainstitute.org/'), ('ASX: Reading company reports', 'https://www.asx.com.au/')]
register_concepts({'fcff': 'Free cash flow to the firm', 'fcf-forecast': 'Forecasting free cash flow', 'nwc-change': 'Change in working capital'})
register_terms({'free cash flow to the firm': 'Cash a business generates for all its funders (lenders and owners) after tax on operations and necessary investment.',
                'capex': 'Capital expenditure: spending on long-lived assets such as equipment and buildings.',
                'nopat': 'Net operating profit after tax: EBIT × (1 − tax rate).'})

L = Lesson('12.4', 'DCF, part 1', 'Forecast free cash flow from the financial statements', sources=SRC)
L.hook(slider('fcf-forecast', 'Guess: EBIT is **$200m** and tax is **30%**. What is the profit after tax on operations?', 0, 300, 10, '200 * 0.7', 10, '$140m: EBIT × (1 − 0.30).', prefix='$', suffix='m'))
L.tryit(tf('fcff', 'True or false: [[free cash flow to the firm]] is cash available to lenders and owners after reinvestment.', True, 'It is what the business can pay out without starving itself.'))
L.core('What a DCF needs', 'A discounted cash flow valuation starts with forecast [[free cash flow to the firm]]. Build it from the statements: take EBIT, tax it, add back depreciation (non-cash), subtract [[capex]] and subtract any increase in working capital.',
       v_steps('EBIT × (1 − tax) = [[NOPAT]]', '+ depreciation', '− capex', '− increase in working capital'))
L.core('Why each step', 'Tax is paid in cash, so subtract it. Depreciation reduced profit but left no cash, so add it back. Capex is real cash spent keeping the business going. Growth ties up working capital: more stock and receivables mean less cash.',
       v_stat('FCF = NOPAT + D&A − capex − ΔNWC', 'cash left for funders'))
L.core('Forecasting', 'Forecast a few years, linking each line to sales: margin, capex as a share of sales and working capital as a share of sales. Be conservative. Forecasts fade to a stable growth rate. Write down your assumptions so you can test them.',
       v_compare(('Sound', ['Tied to sales', 'Conservative', 'Written down']), ('Weak', ['Straight-line hope', 'No evidence'])))
L.example('Worked example: Coast Ltd', 'EBIT **$200m**, tax **30%**, depreciation **$40m**, capex **$60m**, working capital up **$10m**. Free cash flow?',
          v_steps('NOPAT: 200 × 0.7 = **$140m**', '+ 40 − 60 − 10 = **−$30m**', 'FCF = 140 − 30 = **$110m**'))
L.guided(num('fcf-forecast', 'EBIT $150m, tax 30%. NOPAT?', '150 * 0.7', '$150m × 0.70 = $105m.', prefix='$', suffix='m', hint='EBIT × 0.70.'))
L.guided(num('fcf-forecast', 'NOPAT $105m, depreciation $25m, capex $40m, working capital up $5m. FCF?', '105 + 25 - 40 - 5', '$105m + $25m − $40m − $5m = $85m.', prefix='$', suffix='m', hint='Add back D&A, subtract capex and ΔNWC.'))
L.guided(num('nwc-change', 'Sales rise $100m and working capital runs at 10% of sales. Increase in working capital?', '100 * 0.1', '10% × $100m = $10m.', prefix='$', suffix='m', hint='Sales rise × percentage.'))
L.guided(mcq('fcf-forecast', 'Why add back depreciation?', ['It reduced profit but used no cash', ('It is extra income', 'It is not income.')], 0, 'It is a non-cash charge.', hint='Did cash leave?'))
L.independent(num('fcf-forecast', 'EBIT $300m, tax 30%. NOPAT?', '300 * 0.7', '$300m × 0.70 = $210m.', prefix='$', suffix='m', d=2))
L.independent(num('fcf-forecast', 'NOPAT $210m, depreciation $50m, capex $80m, working capital up $15m. FCF?', '210 + 50 - 80 - 15', '$210m + $50m − $80m − $15m = $165m.', prefix='$', suffix='m', d=2))
L.independent(sort('fcff', 'Add to or subtract from NOPAT?', ['Add', 'Subtract'], [('Depreciation', 0), ('Amortisation', 0), ('Capex', 1), ('Rise in working capital', 1)], 'Non-cash adds back. Cash spent subtracts.', d=2))
L.apply('Build one year', 'Take a real company\'s latest statements. Compute one year of free cash flow using the steps.', 'Write the FCF.')
L.recap('FCF = NOPAT + D&A − capex − change in working capital.', 'Tie each line to sales.', 'Write down your assumptions.')
L.review(num('fcf-forecast', 'EBIT $80m, tax 30%. NOPAT?', '80 * 0.7', '$80m × 0.70 = $56m.', prefix='$', suffix='m', d=1))
L.review(tf('fcff', 'True or false: capex is a cash outflow subtracted in the FCF.', True, 'Real money spent on assets.'))
L.review(blank('fcf-forecast', 'Depreciation is a ___ charge, so add it back.', ['non-cash', 'cash'], 0, 'No cash leaves.'))
L.review(mcq('nwc-change', 'Faster growth usually…', ['Ties up more working capital', ('Frees working capital', 'Usually the reverse.'), ('Has no effect', 'It matters.')], 0, 'More stock and receivables.'))
print(L.write())
