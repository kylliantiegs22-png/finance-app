import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('RBA: Education', 'https://www.rba.gov.au/education/'), ('ABS: Consumer Price Index', 'https://www.abs.gov.au/')]
register_concepts({'supply-demand': 'Supply and demand', 'price-shifts': 'What shifts price', 'equilibrium': 'Equilibrium price'})
register_terms({'demand': 'How much of something buyers want at each price. Higher prices usually mean less demand.',
                'supply': 'How much of something sellers offer at each price. Higher prices usually mean more supply.',
                'equilibrium': 'The price where the amount buyers want equals the amount sellers offer.'})

L = Lesson('9.1', 'Supply and demand', 'Predict which way a price moves when supply or demand shifts', sources=SRC)
L.hook(mcq('price-shifts', 'Guess: a storm destroys half the banana crop. What happens to banana prices?', ['They rise', ('They fall', 'Less supply, same demand, so prices go up.'), ('No change', 'Scarcity pushes prices up.')], 0, 'Less [[supply]] with the same [[demand]] pushes price up.'))
L.tryit(tf('supply-demand', 'True or false: at higher prices, buyers usually want less.', True, 'That is the law of [[demand]].'))
L.core('Two forces', '[[Demand]] is how much buyers want at each price: higher price, less wanted. [[Supply]] is how much sellers offer: higher price, more offered. The two meet at the [[equilibrium]] price, where buyers and sellers agree.',
       v_compare(('Demand', ['Higher price → less wanted']), ('Supply', ['Higher price → more offered'])))
L.core('Shifts move the price', 'If demand rises (a trend, higher incomes), price rises. If supply falls (a drought, a strike), price rises. If demand falls or supply rises, price falls. Spot which side changed, then which way it moved.',
       v_steps('Demand up → price up', 'Demand down → price down', 'Supply up → price down', 'Supply down → price up'))
L.core('Why investors care', 'Share prices are also supply and demand. Good news means more buyers, so price rises. Rent, wages and house prices follow the same logic. When something looks stuck, ask who wants it and how much is on offer.',
       v_stat('Price = where buyers meet sellers', 'news shifts both sides'))
L.example('Worked example: concert tickets', 'A band announces a second sold-out show. **2,000** tickets are on sale, but **5,000** fans want one at **$100**. What pressure is on the price?',
          v_steps('Wanted 5,000 vs offered 2,000', 'Shortfall: **3,000** tickets', 'Prices drift up (resale), until demand falls to 2,000'))
L.guided(num('equilibrium', 'At $60, buyers want 800 and sellers offer 500. Shortage in units?', '800 - 500', '800 − 500 = 300 short.', hint='Wanted minus offered.'))
L.guided(num('equilibrium', 'At $80, buyers want 400 and sellers offer 650. Surplus in units?', '650 - 400', '650 − 400 = 250 extra.', hint='Offered minus wanted.'))
L.guided(mcq('price-shifts', 'A new fad makes more people want oat milk. What happens to its price, all else equal?', ['It rises', ('It falls', 'More demand pushes prices up.')], 0, 'Demand up, price up.', hint='Which side moved?'))
L.guided(tf('price-shifts', 'True or false: a surplus tends to push prices down.', True, 'Sellers cut prices to clear stock.', hint='Think of clearance sales.'))
L.independent(num('equilibrium', 'At $50, demand is 1,200 and supply is 900. Shortage?', '1200 - 900', '1,200 − 900 = 300.', d=2))
L.independent(sort('price-shifts', 'Which way does the price tend to move?', ['Price up', 'Price down'], [('Drought cuts supply', 0), ('More buyers arrive', 0), ('New factory doubles supply', 1), ('Fewer customers', 1)], 'Less supply or more demand lifts price.', d=1))
L.independent(match('supply-demand', 'Match the event to its effect.', [('Demand rises', 'Price up'), ('Supply rises', 'Price down'), ('Shortage', 'Pressure to raise price'), ('Surplus', 'Pressure to cut price')], 'Each event moves price a certain way.', d=1))
L.apply('Spot it', 'Pick one price that changed recently (petrol, rent, coffee). Decide whether supply or demand moved.', 'Write the cause in one sentence.')
L.recap('Price settles where buyers and sellers agree.', 'More demand or less supply lifts prices.', 'Always ask which side moved.')
L.review(num('equilibrium', 'Demand 700, supply 450 at $40. Shortage?', '700 - 450', '700 − 450 = 250 short.', d=1))
L.review(tf('supply-demand', 'True or false: more supply with the same demand lowers the price.', True, 'Sellers compete harder.'))
L.review(blank('price-shifts', 'A drought reduces ___, so prices rise.', ['supply', 'demand'], 0, 'Drought cuts supply.'))
L.review(mcq('supply-demand', 'At equilibrium…', ['Buyers and sellers agree on quantity', ('Prices are always low', 'Not necessarily.'), ('Supply is zero', 'No.')], 0, 'Quantity wanted equals quantity offered.'))
print(L.write())
