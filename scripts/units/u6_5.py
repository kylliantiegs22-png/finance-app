import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Risk profile', 'https://moneysmart.gov.au/'), ('ASIC Moneysmart: Investing for a goal', 'https://moneysmart.gov.au/')]
register_concepts({'time-horizon': 'Time horizon', 'risk-tolerance': 'Risk tolerance', 'goal-saving-amount': 'Saving needed for a goal'})
register_terms({'time horizon': 'How long until you need the money. A longer horizon can ride out more ups and downs.',
                'risk tolerance': 'How much of a fall you can stomach without panicking or changing plans. It is partly about money and partly about temperament.'})

L = Lesson('6.5', 'Your investor profile', 'Set a time horizon and risk tolerance for a goal', sources=SRC)
L.hook(mcq('time-horizon', 'Which goal usually calls for the **safest** place for the money?',
           ['A house deposit you need in 18 months', ('Retirement in 35 years', 'A long horizon can ride out bad years.'), ('A far-off goal in 15 years', 'More time allows more growth assets.')], 0,
           'The shorter the [[time horizon]], the less time to recover from a fall, so stable money fits better.'))
L.tryit(tf('risk-tolerance', 'True or false: your [[risk tolerance]] is only about how much money you can afford to lose.', False,
           'It is also about how you react. If a 20% fall would make you sell in a panic, a calmer mix suits you better.'))
L.core('Time horizon', 'Match each goal to its own date. **Under about two years**: keep it stable. **Five to ten years**: a mix can fit. **More than ten years**: more growth assets can be reasonable. One person can have several horizons at once.',
       v_steps('Under ~2 years → stable', '5–10 years → a mix', '10+ years → can accept more growth'))
L.core('Risk tolerance', 'Ask two questions. **Can** you afford a loss: does a fall threaten your rent, bills or goal date? **Would** you hold on through one: would you panic and sell? Your answer is the lower of the two. Be honest, since a plan you abandon in a crash is worse than a calmer one you keep.',
       v_compare(('Ability', ['Can I afford a fall?', 'Income, goals, savings']), ('Willingness', ['Would I hold on?', 'Temperament'])))
L.core('From profile to plan', 'Combine horizon and tolerance into a simple target mix for each goal. Then work out the **saving needed** to reach it, using the maths from Unit 2. This is general education, not a recommendation, and a licensed adviser can give personal advice.',
       v_stat('Goal + date + comfort = a plan', 'general education, not personal advice'))
L.example('Worked example: Ana\'s deposit', 'Ana, a young professional, wants **$30,000** for a house deposit in **3 years**, earning 4% on stable savings. How much a month?',
          v_steps('Rate per month: 4% ÷ 12 = 0.333%', 'Payments needed: about **$786** a month', 'Without interest it would be $833'))
L.guided(sort('time-horizon', 'Sort each goal by its horizon.', ('Short (under 2 years)', 'Long (10+ years)'), [('Holiday next year', 0), ('Car in 18 months', 0), ('Retirement', 1), ('A child\'s education in 15 years', 1)], 'The date drives how much risk the money can take.', hint='How soon is the money needed?'))
L.guided(num('goal-saving-amount', 'Ignoring interest, how much a month to save $30,000 in 36 months?', '30000 / 36', '$30,000 ÷ 36 ≈ $833 a month.', prefix='$', tol=1, hint='Goal ÷ months.'))
L.guided(mcq('risk-tolerance', 'What is the best test of your risk tolerance?', ['Both what you can afford and what you would actually do in a fall', ('How you feel when markets are calm', 'Calm is easy. Test it against a fall.'), ('What a friend does', 'Your situation is your own.')], 0, 'Combine your capacity with your real behaviour.', d=2, hint='Think about a 20% drop.'))
L.guided(tf('time-horizon', 'True or false: you should use one risk level for every goal.', False, 'Each goal has its own date and its own right amount of risk.', hint='Is a house deposit like retirement?'))
L.independent(num('goal-saving-amount', 'A $6,000 goal in 24 months, ignoring interest. How much a month?', '6000 / 24', '$6,000 ÷ 24 = $250.', prefix='$'))
L.independent(num('goal-saving-amount', 'Savings of $500 a month for 5 years, ignoring interest. How much?', '500 * 60', '$500 × 60 = $30,000.', prefix='$', d=2))
L.independent(num('time-horizon', 'A goal is dated 1 March 2031. Today is 1 March 2026. How many years?', '2031 - 2026', '2031 − 2026 = 5 years, so a mix may fit.', suffix=' years', d=2))
L.apply('Write a profile', 'Pick one goal. Write the date, the amount, and what fall you could cope with. Add one word for how you would react.', 'Complete **one line** of your profile.')
L.recap('Match each goal\'s date to how much risk it can take.', 'Risk tolerance is capacity and willingness.', 'The profile then guides the plan and the saving.')
L.review(num('goal-saving-amount', '$12,000 in 48 months, ignoring interest: monthly saving?', '12000 / 48', '$12,000 ÷ 48 = $250.', prefix='$', d=1))
L.review(tf('time-horizon', 'True or false: short horizons usually suit steadier investments.', True, 'There is little time to recover from a fall.'))
L.review(blank('risk-tolerance', 'If a fall would make you sell in a panic, a ___ mix may suit you better.', ['calmer', 'riskier'], 0, 'Choose a mix you can hold.'))
L.review(mcq('time-horizon', 'A 10+ year horizon usually allows…', ['More growth assets', ('Only cash', 'That would be overly cautious for a long horizon.'), ('No risk at all', 'Risk is never zero.')], 0, 'Time allows more growth and recovery.'))
print(L.write())
