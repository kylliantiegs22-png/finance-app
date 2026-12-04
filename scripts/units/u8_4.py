import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('Queensland Revenue Office: Transfer duty rates', 'https://qro.qld.gov.au/duties/transfer-duty/calculate/rates/'), ('QRO: Home concession rates', 'https://qro.qld.gov.au/duties/transfer-duty/calculate/concession-rates/'), ('QRO: First home owner grant', 'https://qro.qld.gov.au/property-concessions-grants/first-home-grant/eligibility/')]
register_concepts({'stamp-duty': 'Queensland transfer (stamp) duty', 'first-home-concession': 'First home concession', 'buying-costs': 'Other costs of buying'})
register_terms({'stamp duty': 'The state tax on a property transfer. In Queensland it is called transfer duty.',
                'conveyancer': 'A licensed professional (or solicitor) who handles the legal side of buying property.',
                'first home concession': 'A reduction in Queensland transfer duty for eligible first home buyers.'})

L = Lesson('8.4', 'Buying costs in Queensland', 'Work out Queensland transfer duty and list the other costs of buying', sources=SRC)
L.hook(mcq('stamp-duty', 'Guess: who is paid [[stamp duty]] when you buy a Queensland home?', ['The state government', ('The seller', 'The buyer pays it.'), ('The bank', 'It is a state tax.')], 0, 'It is a state tax paid by the buyer.'))
L.tryit(tf('first-home-concession', 'True or false: a [[first home concession]] can cut Queensland duty a lot for eligible buyers.', True, 'Under the current rules some buyers pay nothing on lower-priced homes.'))
L.core('Transfer duty', 'Queensland charges transfer duty on a property\'s price. It is a banded scale: nothing up to $5,000, then rising rates. If the home is your own place to live, the **home concession** rate is lower. Investment properties pay standard rates.',
       v_stat('Banded scale', 'price decides the rate'))
L.core('Two sets of rates', 'Standard: {{qldDutyBase540}} on the first $540,000, then {{qldDutyRateOver540}} above that (to $1,000,000). Home concession: {{qldHomeDutyBase540}}, then {{qldHomeDutyRateOver540}} above $540,000. These figures were read from the QRO site, but rules change. Always check the QRO estimator.',
       v_compare(('Investor', ['Standard rates']), ('Home to live in', ['Home concession rates'])))
L.core('First home concession', 'Eligible first home buyers deduct a concession ({{qldFirstHomeConcession}}) from home-concession duty. The result is no duty up to {{qldFirstHomeNilTo}}. The concession then shrinks, and is nil from {{qldFirstHomeEndsAt}}. A $30,000 first home owner grant may apply to new homes. Check eligibility with QRO.',
       v_steps('Home concession duty', 'Subtract the concession', 'Pay what remains'))
L.example('Worked example: Lena buys a $600,000 home', 'Lena buys her **first home** (an established one) for **$600,000**. Duty on the home-concession rate, then the first home concession, vs an investor.',
          v_steps('Home rate: $10,150 + $4.50 × 600 = **$12,850**', 'First home concession −$17,350 → **nil**', 'Investor: $17,325 + $2,700 = **$20,025**'))
L.guided(num('stamp-duty', 'Home concession duty on $650,000? ($10,150 + $4.50 per $100 over $540,000)', 'F["qldHomeDutyBase540"] + F["qldHomeDutyRateOver540"] * (650000 - 540000) / 100', '$10,150 + $4.50 × 1,100 = $15,100.', prefix='$', hint='Work out the $100 steps over $540,000.'))
L.guided(num('stamp-duty', 'Standard (investor) duty on $850,000? ($17,325 + $4.50 per $100 over $540,000)', 'F["qldDutyBase540"] + F["qldDutyRateOver540"] * (850000 - 540000) / 100', '$17,325 + $4.50 × 3,100 = $31,275.', prefix='$', hint='Same method, standard base.'))
L.guided(mcq('first-home-concession', 'Which is the usual order for the first home concession?', ['Work out home-concession duty, then subtract the concession', ('Subtract first, then pick a rate', 'The concession comes off the calculated duty.')], 0, 'Method: rate first, then deduct.', hint='What do you deduct it from?'))
L.guided(tf('buying-costs', 'True or false: stamp duty is the only cost on top of the price.', False, 'Conveyancing, inspections and loan fees come on top.', hint='Think of the whole process.'))
L.independent(num('stamp-duty', 'Home concession duty on $750,000. ($10,150 + $4.50 per $100 over $540,000)', 'F["qldHomeDutyBase540"] + F["qldHomeDutyRateOver540"] * (750000 - 540000) / 100', '$10,150 + $4.50 × 2,100 = $19,600.', prefix='$', d=2))
L.independent(num('first-home-concession', 'First home, $750,000: concession is $8,675 for this price band. Duty payable?', 'F["qldHomeDutyBase540"] + F["qldHomeDutyRateOver540"] * (750000 - 540000) / 100 - 8675', '$19,600 − $8,675 = $10,925.', prefix='$', d=3))
L.independent(sort('buying-costs', 'Sort each cost.', ['Government tax or grant matters', 'Other buying cost'], [('Transfer (stamp) duty', 0), ('First home owner grant', 0), ('Conveyancing', 1), ('Building and pest inspection', 1)], 'Duty and grants come from the state. Conveyancing and inspections are service costs.', d=1))
L.apply('Estimate with QRO', 'Open the QRO transfer duty estimator. Enter a price you might pay, owner-occupied.', 'Write the duty and whether a concession applies.')
L.recap('Duty is a banded state tax and rules change.', 'A first home concession deducts from home-concession duty.', 'Budget for conveyancing and inspections too.')
L.review(num('stamp-duty', 'Home concession duty on $540,000? ($10,150 base)', 'F["qldHomeDutyBase540"]', 'At $540,000 the base is $10,150.', prefix='$', d=1))
L.review(tf('first-home-concession', 'True or false: first-home rules can change, so check QRO.', True, 'Always check the current rates.'))
L.review(blank('buying-costs', 'A ___ handles the legal side of buying property.', ['conveyancer', 'broker'], 0, 'A conveyancer or solicitor.'))
L.review(mcq('stamp-duty', 'Which pays standard duty rates?', ['An investment property', ('A first home', 'Uses concession rates if eligible.'), ('A home you live in', 'Uses home concession rates.')], 0, 'Investors do not get the home concession.'))
print(L.write())
