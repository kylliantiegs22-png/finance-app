import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: CAPM', 'https://www.cfainstitute.org/'), ('RBA: Table F2 Capital market yields', 'https://www.rba.gov.au/statistics/tables/')]
register_concepts({'capm': 'CAPM and cost of equity', 'beta': 'What beta measures', 'risk-premium': 'Risk-free rate and equity risk premium'})
register_terms({'capm': 'Capital asset pricing model: expected return = risk-free rate + beta × equity risk premium.',
                'beta': 'How much a share tends to move relative to the whole market. A beta of 1 moves with the market; above 1 swings more; below 1 swings less.',
                'risk-free rate': 'The return on an investment with essentially no default risk, often taken as the government bond yield.',
                'equity risk premium': 'The extra return investors expect from shares over the risk-free rate, for bearing market risk. It is an estimate, not a fixed fact.'})

L = Lesson('11.3', 'CAPM', 'Estimate cost of equity from the risk-free rate, beta and equity risk premium', sources=SRC)
L.hook(slider('capm', 'Guess: risk-free rate 4%, beta 1, equity risk premium 5%. Expected return?', 0, 15, 1, '4 + 1 * 5', 1, '9%: 4% + 1 × 5%.', suffix='%'))
L.tryit(tf('beta', 'True or false: a [[beta]] above 1 means the share tends to swing more than the market.', True, 'Higher beta, bigger swings.'))
L.core('The formula', '[[CAPM]]: expected return = [[risk-free rate]] + [[beta]] × [[equity risk premium]]. The risk-free rate pays you for waiting. The beta part pays you for market risk. Higher beta, higher required return.',
       v_steps('Risk-free rate', '+ beta × equity risk premium', '= required return'))
L.core('Pick the inputs', 'A common risk-free rate is the 10-year government bond yield. At the time of writing it was {{govBond10y}} (RBA table F2, 25 Nov 2026). The equity risk premium is an estimate; lessons here assume 5%. Beta comes from past share price moves.',
       v_stat('{{govBond10y}} + beta × 5%', 'with the stated assumptions'))
L.core('Limits', 'CAPM is a tidy model, not a law. Beta is backward looking, the premium is a guess, and small changes in inputs move the answer a lot. Use it as a reasoned estimate, then sanity check.',
       v_compare(('Strength', ['Simple', 'Links risk to return']), ('Weakness', ['Inputs are estimates', 'Beta changes'])))
L.example('Worked example: a miner and a utility', 'Risk-free rate **4.8%**, premium **5%**. Miner beta **1.4**, utility beta **0.6**. What does each need to return?',
          v_steps('Miner: 4.8 + 1.4 × 5 = **11.8%**', 'Utility: 4.8 + 0.6 × 5 = **7.8%**', 'Riskier business, higher required return'))
L.guided(num('capm', 'Risk-free 4%, beta 1.2, premium 5%. Expected return?', '4 + 1.2 * 5', '4% + 6% = 10%.', suffix='%', hint='Beta × premium first.'))
L.guided(num('capm', 'Risk-free 4.5%, beta 0.8, premium 5%. Expected return?', '4.5 + 0.8 * 5', '4.5% + 4% = 8.5%.', suffix='%', tol=0.01, hint='Same method.'))
L.guided(num('risk-premium', 'The 10-year yield is {{govBond10y}}, beta 1.1, premium 5%. Expected return?', 'F["govBond10y"] + 1.1 * 5', '{{govBond10y}} + 5.5% = 10.32%.', suffix='%', tol=0.02, hint='Add the premium part to the risk-free rate.'))
L.guided(mcq('beta', 'Which share tends to need a higher required return?', ['One with beta 1.5', ('One with beta 0.5', 'Lower beta, lower required return.')], 0, 'Higher beta means more market risk.', hint='More risk, more return needed.'))
L.independent(num('capm', 'Risk-free 4%, beta 1.5, premium 6%. Expected return?', '4 + 1.5 * 6', '4% + 9% = 13%.', suffix='%', d=2))
L.independent(num('capm', 'Risk-free 5%, beta 0.5, premium 5%. Expected return?', '5 + 0.5 * 5', '5% + 2.5% = 7.5%.', suffix='%', tol=0.01, d=2))
L.independent(sort('beta', 'Higher or lower than the market?', ['More volatile', 'Less volatile'], [('Beta 1.4', 0), ('Beta 1.2', 0), ('Beta 0.7', 1), ('Beta 0.5', 1)], 'Above 1 swings more. Below 1 swings less.', d=1))
L.apply('Try it', 'Pick a company. Find its beta on a free data site. Use the stated risk-free rate and a 5% premium.', 'Write its required return.')
L.recap('CAPM: risk-free + beta × premium.', 'Beta measures sensitivity to the market.', 'Inputs are estimates, so treat it as a guide.')
L.review(num('capm', 'Risk-free 3%, beta 1, premium 5%. Expected return?', '3 + 5', '3% + 5% = 8%.', suffix='%', d=1))
L.review(tf('beta', 'True or false: beta looks at past share price moves.', True, 'It is backward looking.'))
L.review(blank('risk-premium', 'The extra return for taking market risk is the equity risk ___.', ['premium', 'discount'], 0, 'Equity risk premium.'))
L.review(mcq('beta', 'A beta of 1 means the share…', ['Moves about with the market', ('Never moves', 'No.'), ('Moves opposite', 'No.')], 0, 'It tracks the market.'))
print(L.write())
