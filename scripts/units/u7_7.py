import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Property investing', 'https://moneysmart.gov.au/'), ('ASX: A-REITs', 'https://www.asx.com.au/')]
register_concepts({'rental-yield': 'Gross and net rental yield', 'reit': 'What a REIT is', 'property-costs': 'Property holding costs and leverage'})
register_terms({'reit': 'A trust that owns property, such as shopping centres or offices, and pays most of its rent to unit holders. Many trade on the ASX.',
                'rental yield': 'Yearly rent divided by the property value, as a percentage. Gross ignores costs; net subtracts them.',
                'leverage': 'Using borrowed money to invest. It magnifies gains and losses.'})

L = Lesson('7.7', 'Property and REITs', 'Work out rental yield and compare owning a property with a listed REIT', sources=SRC)
L.hook(slider('rental-yield', 'Guess: a $500,000 flat rents for **$25,000** a year. What is the gross [[rental yield]]?', 0, 15, 1, '25000 / 500000 * 100', 1, '5%. Gross yield = yearly rent ÷ property value.', suffix='%'))
L.tryit(tf('reit', 'True or false: you can invest in property through a [[REIT]] on the ASX without buying a whole building.', True, 'You buy units, so you can start small.'))
L.core('Owning a property', 'Property can earn rent and grow in value. But it is one big, hard-to-sell asset, and it costs money to hold: rates, insurance, repairs, agent fees. Borrowing to buy ([[leverage]]) magnifies gains and losses.',
       v_compare(('Direct property', ['One big asset', 'Costs to hold', 'Slow to sell']), ('REIT', ['Small amounts', 'Trades on the ASX', 'Quick to sell'])))
L.core('Yield: gross versus net', 'Gross [[rental yield]] is yearly rent ÷ price. Net yield subtracts the costs of owning it first. Net is the real number. A property with high rent but heavy costs can be worse than it looks.',
       v_steps('Gross = rent ÷ price', 'Net = (rent − costs) ÷ price', 'Net is the honest one'))
L.core('REITs', 'A [[REIT]] pools money to own many properties and pays out most of the rent. It trades like a share, so its price can swing even when the buildings do not. You get property exposure without a deposit, a loan or a tenant to chase.',
       v_stat('Property, in small units', 'priced like shares'))
L.example('Worked example: Kai\'s rental', 'Kai\'s unit is worth **$400,000** and rents for **$22,000** a year. Costs (rates, insurance, repairs, agent) are **$6,000**. Gross and net yield?',
          v_steps('Gross: $22,000 ÷ $400,000 = **5.5%**', 'Net rent: $22,000 − $6,000 = **$16,000**', 'Net: $16,000 ÷ $400,000 = **4%**'))
L.guided(num('rental-yield', 'Rent $18,000 a year on a $300,000 property. Gross yield?', '18000 / 300000 * 100', '$18,000 ÷ $300,000 = 6%.', suffix='%', hint='Rent ÷ price × 100.'))
L.guided(num('rental-yield', 'Rent $18,000, costs $5,400, property $300,000. Net yield?', '(18000 - 5400) / 300000 * 100', '$12,600 ÷ $300,000 = 4.2%.', suffix='%', tol=0.01, hint='Subtract costs first.'))
L.guided(mcq('property-costs', 'Which is a holding cost of a rental property?', ['Council rates and insurance', ('Dividend franking', 'That is a shares thing.'), ('Brokerage on units', 'That is for REITs.')], 0, 'Rates and insurance come regardless of rent.', hint='Think of ongoing bills.'))
L.guided(tf('property-costs', 'True or false: borrowing to buy property can magnify losses as well as gains.', True, 'Leverage works both ways.', hint='Think leverage.'))
L.independent(num('rental-yield', 'Rent $26,000 on a $520,000 property. Gross yield?', '26000 / 520000 * 100', '$26,000 ÷ $520,000 = 5%.', suffix='%', d=2))
L.independent(num('rental-yield', 'Rent $26,000, costs $7,800, property $520,000. Net yield?', '(26000 - 7800) / 520000 * 100', '$18,200 ÷ $520,000 = 3.5%.', suffix='%', tol=0.01, d=3))
L.independent(sort('reit', 'Which fits better?', ['REIT', 'Direct property'], [('Buy $500 of units', 0), ('Needs a deposit and loan', 1), ('Sell in a day', 0), ('You deal with tenants', 1)], 'REITs are small and liquid. Direct property is big and slow.', d=2))
L.apply('Net it out', 'Take any rental listing, estimate its yearly rent, then guess yearly costs honestly.', 'Write the **net yield**.')
L.recap('Gross yield is rent ÷ price. Net subtracts costs.', 'A REIT gives property exposure in small, tradable units.', 'Borrowing magnifies gains and losses.')
L.review(num('rental-yield', 'Rent $12,000 on a $200,000 property. Gross yield?', '12000 / 200000 * 100', '$12,000 ÷ $200,000 = 6%.', suffix='%', d=1))
L.review(tf('reit', 'True or false: a REIT trades like a share.', True, 'Units trade on the ASX.'))
L.review(blank('property-costs', 'Using borrowed money to invest is called ___.', ['leverage', 'franking'], 0, 'It magnifies results.'))
L.review(mcq('rental-yield', 'Net yield is…', ['(Rent − costs) ÷ price', ('Rent ÷ price', 'That is gross.'), ('Price ÷ rent', 'Backwards.')], 0, 'Costs come off first.'))
print(L.write())
