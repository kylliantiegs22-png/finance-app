import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ABS: Australian National Accounts', 'https://www.abs.gov.au/'), ('RBA: Education: The business cycle', 'https://www.rba.gov.au/education/')]
register_concepts({'gdp': 'What GDP measures', 'business-cycle': 'Phases of the business cycle', 'recession': 'Recession and recovery'})
register_terms({'gdp': 'Gross domestic product: the value of goods and services produced in a country in a period.',
                'business cycle': 'The pattern of economic growth speeding up, peaking, slowing and recovering.',
                'recession': 'A period of economic decline. A common rule of thumb is two quarters in a row of falling real GDP.'})

L = Lesson('9.2', 'GDP and the business cycle', 'Name the cycle\'s phases and what markets tend to do in each', sources=SRC)
L.hook(slider('gdp', 'Guess: if an economy of $2,000 billion grows 3%, how many billions does it add?', 0, 200, 10, '2000 * 0.03', 10, '$60 billion: 3% of $2,000 billion.', prefix='$', suffix='b'))
L.tryit(tf('gdp', 'True or false: [[GDP]] measures the value of what a country produces.', True, 'It adds up goods and services produced in a period.'))
L.core('GDP in one line', '[[GDP]] is the value of goods and services produced in a country over a period. The ABS publishes it every quarter. "Real" GDP strips out price rises, so it shows growth in actual output. Year-ended real GDP growth was {{gdpGrowthYear}} in the September quarter 2026.',
       v_stat('Output, adjusted for prices', 'real GDP'))
L.core('The cycle', 'Economies cycle: **expansion** (growth, jobs), **peak**, **contraction** (slowdown), **trough**, then recovery. A [[recession]] is a sustained fall in output. Cycles are not regular, and no one calls the turn reliably.',
       v_steps('Expansion', 'Peak', 'Contraction', 'Trough → recovery'))
L.core('Cycle and markets', 'Share markets look ahead. They often fall before the economy does, and recover before the data does. Defensive businesses (food, utilities) hold up better in slowdowns, cyclical ones (travel, building) swing more.',
       v_compare(('Cyclical', ['Travel, building', 'Swings with growth']), ('Defensive', ['Food, utilities', 'Steadier'])))
L.example('Worked example: Jo and the slowdown', 'Real GDP growth goes **+0.5%**, then **−0.2%**, then **−0.4%** over three quarters. Is this a recession by the rule of thumb?',
          v_steps('Quarter 1: +0.5% (growing)', 'Quarters 2 and 3: **−0.2%, −0.4%**', 'Two quarters in a row of decline: **yes**'))
L.guided(num('gdp', 'An economy of $1,500 billion grows 2.4%. How many billions added?', '1500 * 0.024', '2.4% of $1,500b = $36b.', prefix='$', suffix='b', hint='Size × rate.'))
L.guided(num('gdp', 'Nominal growth is 6%, inflation is 4%. Approximate real growth?', '6 - 4', '6% − 4% ≈ 2%.', suffix='%', hint='Take off the price rises.'))
L.guided(mcq('business-cycle', 'Which comes right after a peak?', ['Contraction', ('Expansion', 'Expansion comes before the peak.')], 0, 'Peak, then contraction.', hint='Think of the order.'))
L.guided(tf('recession', 'True or false: a recession always lasts a full year.', False, 'The rule of thumb is two quarters, not a fixed year.', hint='Check the rule of thumb.'))
L.independent(num('gdp', '$1,800 billion grows 2.5%. How many billions added?', '1800 * 0.025', '2.5% of $1,800b = $45b.', prefix='$', suffix='b', d=2))
L.independent(num('gdp', 'Nominal growth 7.5%, inflation 3.5%. Approximate real growth?', '7.5 - 3.5', '7.5% − 3.5% ≈ 4%.', suffix='%', d=2))
L.independent(order('business-cycle', 'Order the cycle.', ['Expansion', 'Peak', 'Contraction', 'Trough'], 'Up, top, down, bottom.', d=1))
L.apply('Find the latest', 'Look up the latest GDP release from the ABS. Note the quarter and year-ended growth.', 'Write them down.')
L.recap('GDP is the value of what a country produces.', 'The cycle: expansion, peak, contraction, trough.', 'Markets look ahead of the data.')
L.review(num('gdp', '3% of a $1,000 billion economy, in billions?', '1000 * 0.03', '3% of $1,000b = $30b.', prefix='$', suffix='b', d=1))
L.review(tf('gdp', 'True or false: real GDP strips out price rises.', True, 'That shows actual output growth.'))
L.review(blank('recession', 'A common rule of thumb for a recession is two quarters of ___ real GDP.', ['falling', 'rising'], 0, 'Falling output.'))
L.review(mcq('business-cycle', 'A trough is the…', ['Low point before recovery', ('High point', 'That is the peak.'), ('Inflation target', 'No.')], 0, 'The bottom of the cycle.'))
print(L.write())
