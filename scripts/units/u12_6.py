import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Asset allocation', 'https://moneysmart.gov.au/'), ('CFA Institute: Portfolio management', 'https://www.cfainstitute.org/')]
register_concepts({'allocation-mix': 'Asset allocation mix', 'portfolio-return': 'Expected return of a mix', 'alloc-horizon': 'Allocation by goal and horizon', 'correlation': 'Diversification and correlation'})
register_terms({'correlation': 'How closely two investments move together. Low correlation means they do not always fall at the same time, which helps diversification.',
                'growth assets': 'Investments expected to grow in value, mainly shares and property, with bigger swings.',
                'defensive assets': 'Investments expected to be steadier, such as cash and bonds, with smaller returns.'})

L = Lesson('12.6', 'Asset allocation', 'Build a portfolio mix for a goal and time horizon', sources=SRC)
L.hook(slider('portfolio-return', 'Guess: 70% in shares expected to return 8%, 30% in bonds expected to return 4%. What is the portfolio\'s expected return?', 0, 12, 1, '0.7 * 8 + 0.3 * 4', 0.5, '6.8%: weighted average.', suffix='%'))
L.tryit(tf('allocation-mix', 'True or false: how you split money across asset types matters more than picking individual shares.', True, 'The mix drives most of a portfolio\'s risk and return.'))
L.core('The mix drives it', 'Asset allocation is how you split money among [[growth assets]] (shares, property) and [[defensive assets]] (cash, bonds). Most of a portfolio\'s ups and downs come from this split, not from individual picks.',
       v_compare(('Growth assets', ['Shares, property', 'Higher return, bigger swings']), ('Defensive assets', ['Cash, bonds', 'Steadier, lower return'])))
L.core('Goal and horizon', 'Money needed in two years should be mostly defensive. Money for 20 years can be mostly growth, since there is time to recover from falls. Your comfort with losses matters too: a plan you abandon in a crash does not work.',
       v_steps('Define the goal', 'Set the time horizon', 'Choose a mix you can hold', 'Review yearly'))
L.core('Diversifying', 'Mixing assets with low [[correlation]] smooths the ride, since they do not always fall together. Add global shares to Australian ones, bonds to shares. Diversification cuts risk, though it cannot remove it.',
       v_stat('Expected return = Σ weight × return', 'risk falls with low correlation'))
L.example('Worked example: Noah\'s mix', 'Noah, 30, saves for retirement. He picks **80%** shares (expected **8%**) and **20%** bonds (expected **4%**). Expected return? Compare a cautious **40/60** mix.',
          v_steps('80/20: 0.8 × 8 + 0.2 × 4 = **7.2%**', '40/60: 0.4 × 8 + 0.6 × 4 = **5.6%**', 'Higher return came with bigger swings'))
L.guided(num('portfolio-return', '60% shares at 8%, 40% bonds at 4%. Expected return?', '0.6 * 8 + 0.4 * 4', '4.8 + 1.6 = 6.4%.', suffix='%', tol=0.01, hint='Weights times returns.'))
L.guided(num('portfolio-return', '50% shares at 9%, 30% bonds at 4%, 20% cash at 2%. Expected return?', '0.5 * 9 + 0.3 * 4 + 0.2 * 2', '4.5 + 1.2 + 0.4 = 6.1%.', suffix='%', tol=0.01, hint='Three weights.'))
L.guided(num('allocation-mix', 'A $50,000 portfolio is 70% growth. Dollars in growth assets?', '50000 * 0.7', '70% of $50,000 = $35,000.', prefix='$', hint='Total × weight.'))
L.guided(mcq('alloc-horizon', 'You need a house deposit in 18 months. Which mix fits?', ['Mostly defensive', ('Mostly shares', 'A fall could leave you short.')], 0, 'Short horizon, steady assets.', hint='How long can you wait?'))
L.independent(num('portfolio-return', '90% shares at 8%, 10% cash at 2%. Expected return?', '0.9 * 8 + 0.1 * 2', '7.2 + 0.2 = 7.4%.', suffix='%', tol=0.01, d=2))
L.independent(num('allocation-mix', 'A $120,000 portfolio is 25% defensive. Dollars in defensive assets?', '120000 * 0.25', '25% of $120,000 = $30,000.', prefix='$', d=2))
L.independent(sort('alloc-horizon', 'Growth-heavy or defensive-heavy?', ['Growth-heavy', 'Defensive-heavy'], [('Retirement in 30 years', 0), ('Long-term wealth, can ride dips', 0), ('Deposit needed in a year', 1), ('Cannot sleep during falls', 1)], 'Time and comfort decide.', d=1))
L.apply('Draft a mix', 'Pick one goal, its time horizon and a growth/defensive split.', 'Write the split and why.')
L.recap('The mix drives most of risk and return.', 'Horizon and comfort set the split.', 'Low-correlation assets smooth the ride.')
L.review(num('portfolio-return', '50/50 shares at 8% and bonds at 4%. Expected return?', '0.5 * 8 + 0.5 * 4', '4 + 2 = 6%.', suffix='%', d=1))
L.review(tf('alloc-horizon', 'True or false: a long horizon can usually hold more growth assets.', True, 'Time to recover from dips.'))
L.review(blank('allocation-mix', 'Investments that do not move together have low ___.', ['correlation', 'tax'], 0, 'Low correlation helps diversify.'))
L.review(mcq('allocation-mix', 'Defensive assets include…', ['Cash and bonds', ('Shares only', 'Growth assets.'), ('Crypto', 'Not defensive.')], 0, 'Steadier assets.'))
print(L.write())
