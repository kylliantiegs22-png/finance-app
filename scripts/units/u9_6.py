import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ABS: Labour Force, Australia', 'https://www.abs.gov.au/'), ('RBA Table H5: Labour force', 'https://www.rba.gov.au/statistics/')]
register_concepts({'unemployment': 'The unemployment rate', 'wage-growth': 'Wages and real pay', 'labour-market': 'Tight and slack labour markets'})
register_terms({'unemployment rate': 'The share of people in the labour force who are looking for work and could start but do not have a job.',
                'labour force': 'People who are employed plus those actively looking for work.',
                'real wages': 'Pay after taking inflation into account, which shows what your pay can actually buy.'})

L = Lesson('9.6', 'Jobs and wages', 'Read the unemployment rate and judge pay rises against inflation', sources=SRC)
L.hook(slider('unemployment', 'Guess: 1,000 people are in the labour force and 49 are looking for work. What is the unemployment rate?', 0, 15, 1, '49 / 1000 * 100', 1, '4.9%. Unemployed ÷ labour force.', suffix='%'))
L.tryit(tf('unemployment', 'True or false: someone who is not looking for work counts as unemployed.', False, 'The [[unemployment rate]] only counts people actively looking.'))
L.core('The unemployment rate', 'The [[unemployment rate]] is people looking for work as a share of the [[labour force]]. It was {{unemploymentRate}} in October 2026 (seasonally adjusted, ABS data via RBA table H5). It lags the economy and leads to wage pressure.',
       v_stat('Unemployed ÷ labour force', 'ABS, monthly'))
L.core('Tight versus slack', 'When unemployment is low, workers have more bargaining power and wages tend to rise faster, which can push inflation. When it is high, wage growth slows and spending weakens. The RBA watches jobs and wages for this reason.',
       v_compare(('Tight labour market', ['Low unemployment', 'Faster wage growth']), ('Slack labour market', ['High unemployment', 'Slower wage growth'])))
L.core('Wages versus prices', 'A pay rise matters after prices. [[Real wages]] ≈ wage growth minus inflation. If your pay rises 3% and prices rise {{cpiAnnual}}, you can buy less than before. Negotiate with inflation in mind.',
       v_steps('Pay rise %', 'Minus inflation %', '= Real pay change'))
L.example('Worked example: Sam\'s raise', 'Sam, a graduate nurse, earns **$70,000** and gets a **3%** raise, while prices rise **4%**. What is the dollar raise, and the approximate real change?',
          v_steps('Raise: $70,000 × 3% = **$2,100**', 'Real: 3% − 4% = **−1%**', 'Pay rose, but buying power fell'))
L.guided(num('unemployment', '40 people are unemployed in a labour force of 800. Rate?', '40 / 800 * 100', '40 ÷ 800 = 5%.', suffix='%', hint='Unemployed ÷ labour force.'))
L.guided(num('wage-growth', 'A $60,000 salary gets a 4% raise. Dollar raise?', '60000 * 0.04', '4% of $60,000 = $2,400.', prefix='$', hint='Salary × rate.'))
L.guided(num('wage-growth', 'Pay rises 5%, inflation is 3.5%. Approximate real change?', '5 - 3.5', '5% − 3.5% = 1.5%.', suffix='%', tol=0.05, hint='Subtract inflation.'))
L.guided(mcq('labour-market', 'Unemployment is very low. What tends to happen to wage growth?', ['It tends to rise', ('It tends to fall', 'Workers have more power, so pay rises.')], 0, 'Tight markets lift wages.', hint='Who has bargaining power?'))
L.independent(num('unemployment', '36 unemployed in a labour force of 900. Rate?', '36 / 900 * 100', '36 ÷ 900 = 4%.', suffix='%', d=2))
L.independent(num('wage-growth', '$85,000 salary, 2.8% rise. Dollar raise (nearest dollar)?', '85000 * 0.028', '2.8% of $85,000 = $2,380.', prefix='$', d=2))
L.independent(sort('labour-market', 'Tight or slack?', ['Tight', 'Slack'], [('Low unemployment', 0), ('Employers struggle to hire', 0), ('Many job seekers per vacancy', 1), ('Slow wage growth', 1)], 'Tight markets favour workers.', d=1))
L.apply('Check your raise', 'Compare your last pay rise (%) with inflation over the same year.', 'Write whether your real pay rose or fell.')
L.recap('Unemployment is the share of job seekers in the labour force.', 'Tight labour markets lift wages.', 'Real pay is pay growth minus inflation.')
L.review(num('wage-growth', '$50,000 salary, 3% raise. Dollar raise?', '50000 * 0.03', '3% of $50,000 = $1,500.', prefix='$', d=1))
L.review(tf('unemployment', 'True or false: the unemployment rate only counts people looking for work.', True, 'Not-looking people are outside the labour force.'))
L.review(blank('wage-growth', 'Pay rise minus inflation gives ___ wage change.', ['real', 'nominal'], 0, 'Real wage change.'))
L.review(mcq('labour-market', 'A slack labour market means…', ['Plenty of people looking for work', ('Lots of vacancies', 'That is tight.'), ('High wage growth', 'Usually slower.')], 0, 'More job seekers than jobs.'))
print(L.write())
