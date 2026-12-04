import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SUP = [('ASIC Moneysmart: Super investment options', 'https://moneysmart.gov.au/'), ('ATO: YourSuper comparison tool', 'https://www.ato.gov.au/calculators-and-tools/super-yoursuper-comparison-tool')]
register_concepts({'super-options': 'Super investment options', 'option-mix': 'What is inside an option', 'option-fit': 'Matching an option to you'})
register_terms({'growth assets': 'Investments like shares and property, expected to grow more over time but with bigger ups and downs.',
                'defensive assets': 'Investments like cash and bonds, expected to grow less but with smaller swings.'})

L = Lesson('5.4', 'Investment options', 'Match growth, balanced and conservative options to age and risk tolerance', sources=SUP)
L.hook(mcq('option-fit', 'Mia, 25, will not touch her super for about 40 years. Which type of option does her long time horizon usually allow?',
           ['One with more growth assets, accepting bigger swings', ('The most conservative option only', 'It may give up too much growth over 40 years.'), ('Whichever has the nicest name', 'Check what is inside the option.')], 0,
           'A long time horizon can ride out bad years, so more [[growth assets]] are often a reasonable fit. It is a choice about risk, not a rule.'))
L.tryit(tf('super-options', 'True or false: your super fund invests your money in the same way regardless of the option you pick.', False,
           'Options differ in the mix of growth and [[defensive assets]], so risk and return differ.'))
L.core('Options are a risk dial', 'Most funds offer options such as **growth**, **balanced** and **conservative**. They differ in how much sits in [[growth assets]] (shares, property) versus [[defensive assets]] (cash, bonds). More growth means higher expected returns and bigger swings. Names vary, so read the actual mix.',
       v_compare(('Conservative', ['Mostly defensive', 'Smaller swings']), ('Balanced', ['A mix of both']), ('Growth', ['Mostly growth assets', 'Bigger swings'])))
L.core('Age and time horizon', 'Time to retirement is the main guide. With decades to go, a bad year has time to recover. Closer to needing the money, falls hurt more. Some funds offer **lifecycle** options that shift towards safety as you age.',
       v_steps('Decades away → growth can suit', 'Nearing retirement → more defensive', 'Lifecycle options shift for you'))
L.core('Your comfort counts too', 'Capacity matters, but so does comfort. If a 20% fall would make you sell in a panic, a calmer option may serve you better. Switching options after a crash locks in losses. Pick a mix you can hold through bad years, then leave it alone.',
       v_stat('Hold through bad years', 'selling after a fall locks in the loss'))
L.example('Worked example: a $100,000 balance', 'An example only: a growth option holds about 85% growth assets, a conservative option about 30%. Suppose growth assets fall 20%. What happens on **$100,000**?',
          v_steps('Growth: $100,000 × 85% × 20% = **$17,000** drop', 'Conservative: $100,000 × 30% × 20% = **$6,000** drop', 'Less risk means a smaller fall and slower growth'))
L.guided(num('option-mix', 'In the growth option, how much of $100,000 is in growth assets (85%)?', '100000 * 0.85', '$100,000 × 85% = $85,000.', prefix='$', hint='85% of $100,000.'))
L.guided(num('option-mix', 'If growth assets fall 20%, what is the loss on that $85,000?', '85000 * 0.2', '$85,000 × 20% = $17,000.', prefix='$', hint='20% of $85,000.'))
L.guided(sort('option-fit', 'Sort each person by the kind of option that may fit their situation.', ('More growth may suit', 'More defensive may suit'),
              [('25, many years to retirement', 0), ('35, steady job, long horizon', 0), ('63, retiring in two years', 1), ('Cannot cope with seeing a fall', 1), ('Needs the money next year', 1)],
              'Long horizons and a high tolerance for swings fit growth. Short horizons and low tolerance fit more defensive options.', hint='How long until the money is needed?'))
L.guided(tf('option-fit', 'True or false: after a market fall, switching to cash is usually a good way to protect your balance.', False, 'Switching after a fall locks in the loss and misses the recovery. Choose a mix you can hold.', d=2, hint='When would you be selling?'))
L.independent(num('option-mix', 'A balanced option holds 60% growth assets. On $50,000, how many dollars are in growth assets?', '50000 * 0.6', '$50,000 × 60% = $30,000.', prefix='$'))
L.independent(num('option-mix', 'If those growth assets fall 25%, how many dollars are lost?', '50000 * 0.6 * 0.25', '$30,000 × 25% = $7,500.', prefix='$', d=2))
L.independent(num('option-fit', 'That $7,500 loss is what percentage of the whole $50,000 balance?', '7500 / 50000 * 100', '$7,500 ÷ $50,000 = 15%.', suffix='%', d=2))
L.apply('Find your option', 'Check which investment option your super is in, and read its mix of growth and defensive assets. Is it the one you chose, or the default?', 'Note your **option** and its **growth share**.')
L.recap('Options set your risk: more growth means bigger swings.', 'Time horizon is the main guide; comfort matters too.', 'Don\'t switch after a fall.')
L.review(num('option-mix', '$40,000 at 70% growth assets: how much is in growth?', '40000 * 0.7', '$40,000 × 70% = $28,000.', prefix='$', d=1))
L.review(tf('option-fit', 'True or false: a longer time horizon usually allows more growth assets.', True, 'Time lets investments recover from bad years.'))
L.review(blank('super-options', 'Cash and bonds are ___ assets.', ['defensive', 'growth'], 0, 'Cash and bonds are defensive: smaller swings, lower expected growth.'))
L.review(mcq('super-options', 'What does a balanced option usually hold?', ['A mix of growth and defensive assets', ('Only cash', 'That is more conservative.'), ('Only shares', 'That is a growth-heavy mix.')], 0, 'Balanced options blend both.'))
print(L.write())
