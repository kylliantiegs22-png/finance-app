import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASX: Raising capital', 'https://www.asx.com.au/'), ('ASIC: Fundraising', 'https://asic.gov.au/')]
register_concepts({'debt-vs-equity': 'Debt versus equity funding', 'ipo': 'IPOs and listing', 'dilution': 'Dilution from new shares'})
register_terms({'ipo': 'Initial public offering: when a company sells shares to the public for the first time and lists on an exchange.',
                'placement': 'A capital raising where a company sells new shares to selected large investors, usually quickly.',
                'rights issue': 'A raising where existing shareholders are offered the right to buy new shares, often at a discount.',
                'dilution': 'The fall in each existing shareholder\'s percentage ownership when new shares are issued.'})

L = Lesson('11.1', 'How companies raise money', 'Compare debt, equity, IPOs and capital raisings', sources=SRC)
L.hook(mcq('debt-vs-equity', 'Guess: which funding must be repaid with interest, whatever the profit?', ['Debt', ('Equity', 'Shareholders share in profits instead of fixed repayment.')], 0, 'Debt has fixed repayments. Equity does not.'))
L.tryit(tf('ipo', 'True or false: an [[IPO]] is when a company first sells shares to the public.', True, 'It is the first listing.'))
L.core('Two ways to fund', '**Debt**: borrow from banks or bond investors, with interest and a repayment date. **Equity**: sell ownership (shares). Debt is cheaper but adds risk. Equity has no fixed payments, but it shares future profits and control.',
       v_compare(('Debt', ['Fixed repayments', 'Cheaper', 'Adds risk']), ('Equity', ['No fixed payments', 'Shares profits and control'])))
L.core('Going public', 'In an [[IPO]], a company sells shares to the public and lists on the ASX. It raises cash and gets a market price, but faces reporting rules. Later it can raise more via a [[placement]] to large investors or a [[rights issue]] to existing holders.',
       v_steps('IPO: first listing', 'Placement: quick, to institutions', 'Rights issue: offered to current holders'))
L.core('Dilution', 'Issuing new shares spreads ownership. If you own 1% of 100 million shares and 25 million new ones are issued, you own less: [[dilution]]. Raising equity at a good price, for a good use, can still help you.',
       v_stat('New shares → smaller slice', 'unless you take part'))
L.example('Worked example: Ava\'s stake', 'Ava owns **1,000,000** of **100,000,000** shares. The company issues **25,000,000** new shares. What share does she own before and after?',
          v_steps('Before: 1m ÷ 100m = **1%**', 'After: 1m ÷ 125m = **0.8%**', 'Dilution: down **0.2** points'))
L.guided(num('dilution', 'You own 2,000,000 of 50,000,000 shares. Ownership %?', '2000000 / 50000000 * 100', '2m ÷ 50m = 4%.', suffix='%', hint='Your shares ÷ all shares.'))
L.guided(num('dilution', 'The company issues 10,000,000 new shares. New ownership %? (nearest tenth)', '2000000 / 60000000 * 100', '2m ÷ 60m ≈ 3.3%.', suffix='%', tol=0.05, hint='Divide by the new total.'))
L.guided(num('debt-vs-equity', 'A company raises $20m by selling 4m new shares. Price per share?', '20 / 4', '$20m ÷ 4m = $5.', prefix='$', hint='Raised ÷ shares.'))
L.guided(mcq('debt-vs-equity', 'A business has steady cash flow and wants cheap funding. Which fits?', ['Debt', ('Equity', 'It is usually dearer.')], 0, 'Steady cash can service debt.', hint='Which is cheaper?'))
L.independent(num('dilution', 'You own 500,000 of 20,000,000 shares. Ownership %?', '500000 / 20000000 * 100', '500,000 ÷ 20,000,000 = 2.5%.', suffix='%', d=2))
L.independent(num('dilution', '5,000,000 new shares are issued. New ownership %?', '500000 / 25000000 * 100', '500,000 ÷ 25,000,000 = 2%.', suffix='%', d=2))
L.independent(match('ipo', 'Match the term.', [('IPO', 'First sale to the public'), ('Placement', 'New shares to large investors'), ('Rights issue', 'Offer to existing holders'), ('Debt', 'Borrowing to be repaid')], 'Each term has a distinct meaning.', d=1))
L.apply('Spot a raising', 'Search ASX announcements for a recent capital raising. Note whether it was debt or equity and why.', 'Write the purpose.')
L.recap('Debt is cheaper but adds risk.', 'Equity has no fixed payments but dilutes owners.', 'Raisings: IPO, placement, rights issue.')
L.review(num('dilution', 'You own 1m of 40m shares. Ownership %?', '1 / 40 * 100', '1m ÷ 40m = 2.5%.', suffix='%', d=1))
L.review(tf('debt-vs-equity', 'True or false: equity requires fixed repayments.', False, 'Debt does. Equity does not.'))
L.review(blank('dilution', 'Issuing new shares can ___ existing owners.', ['dilute', 'reward'], 0, 'It reduces ownership share.'))
L.review(mcq('ipo', 'A rights issue offers new shares to…', ['Existing shareholders', ('Only banks', 'No.'), ('The government', 'No.')], 0, 'Current holders get the first chance.'))
print(L.write())
