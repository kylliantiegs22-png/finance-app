import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('Scamwatch', 'https://www.scamwatch.gov.au/'), ('ASIC Moneysmart: Investment scams', 'https://moneysmart.gov.au/')]
register_concepts({'scam-signs': 'Red flags of a scam', 'scam-types': 'Common scam types', 'scam-response': 'What to do if scammed'})
register_terms({'scam': 'A deception to get your money or details. It often uses pressure, secrecy and promises of easy returns.',
                'phishing': 'A message that pretends to be a trusted organisation to trick you into giving up passwords or money.',
                'scamwatch': 'The Australian Government site where you can report scams and read warnings.'})

L = Lesson('8.8', 'Scams', 'Spot investment, crypto and impersonation scams, and know how to report them', sources=SRC)
L.hook(mcq('scam-signs', 'Guess: an unknown "adviser" messages you promising 3% a week with no risk. What is it most likely?', ['A [[scam]]', ('A bargain', 'Too good to be true.'), ('A legal fund', 'Legal funds do not guarantee returns.')], 0, 'High, guaranteed, fast returns are the classic sign.'))
L.tryit(tf('scam-signs', 'True or false: a real bank will ask you to move money to a "safe account".', False, 'Banks never do. That is an impersonation scam.'))
L.core('The red flags', 'Scams use **pressure** ("act now"), **secrecy**, **guaranteed returns**, unusual payment methods and contact you did not ask for. Slow down. A genuine offer survives a day of checking.',
       v_steps('Unexpected contact', 'Pressure to act now', 'Guaranteed returns', 'Hard-to-reverse payment'))
L.core('Common types', '**Investment** scams promise huge returns, often via fake trading or crypto apps. **Impersonation** scams pose as banks, police or the ATO. [[Phishing]] links steal logins. **Romance** scams build trust before asking for money.',
       v_compare(('Investment / crypto', ['Fake apps', 'Guaranteed returns']), ('Impersonation', ['Pretend to be a bank, police or ATO'])))
L.core('If it happens', 'Contact your bank straight away using the number on your card, change your passwords, and report it to [[Scamwatch]]. Do not be embarrassed: scammers target smart people. Speed gives you the best chance of recovering money.',
       v_steps('Call your bank', 'Change passwords', 'Report to Scamwatch', 'Watch for follow-up scams'))
L.example('Worked example: Raj\'s "trading app"', 'Raj is promised **10% a week** on **$5,000**. If it were real, what would that become in 52 weeks, and what does that tell him?',
          v_steps('1.10^52 ≈ **142**', '$5,000 × 142 ≈ **$710,000** from one year', 'Impossible, so it must be a scam'))
L.guided(num('scam-signs', '$1,000 at 5% a week for 10 weeks, compounding. End value, nearest dollar?', '1000 * 1.05^10', '$1,000 × 1.05^10 ≈ $1,629.', prefix='$', tol=2, hint='Multiply by 1.05 ten times.'))
L.guided(num('scam-signs', 'A fake fund promises 2% a week. Ignoring compounding, roughly what yearly percentage is that? (52 weeks)', '2 * 52', '2% × 52 = 104% a year.', suffix='%', hint='Weekly rate × weeks.'))
L.guided(mcq('scam-response', 'You paid a scammer by bank transfer an hour ago. First step?', ['Call your bank using the number on your card', ('Wait to see if they reply', 'Speed matters.')], 0, 'Banks can sometimes stop or recall payments.', hint='Who can stop the payment?'))
L.guided(tf('scam-signs', 'True or false: only careless people fall for scams.', False, 'Scammers target everyone with convincing tactics.', hint='Think about how professional scams look.'))
L.independent(num('scam-signs', '$2,000 at 4% a week for 20 weeks. End value, nearest dollar?', '2000 * 1.04^20', '$2,000 × 1.04^20 ≈ $4,382.', prefix='$', tol=3, d=3))
L.independent(sort('scam-types', 'Scam or normal?', ['Scam sign', 'Normal'], [('Guaranteed returns', 0), ('Pressure to pay today', 0), ('Prospectus and fee disclosure', 1), ('Contact via your own broker app', 1)], 'Pressure and guarantees signal scams.', d=1))
L.independent(order('scam-response', 'Order of actions.', ['Call your bank', 'Change passwords', 'Report to Scamwatch', 'Watch for follow-up scams'], 'Stop money first, then secure, then report.', d=2))
L.apply('Scam drill', 'Write the three red flags you would check first on any unexpected offer.', 'Save them in your notes.')
L.recap('Pressure, secrecy and guarantees are red flags.', 'Impersonation and investment scams are common.', 'Act fast: bank first, then report.')
L.review(num('scam-signs', '1% a week for 52 weeks (no compounding). Yearly percentage?', '1 * 52', '1% × 52 = 52%.', suffix='%', d=1))
L.review(tf('scam-response', 'True or false: you should report scams to Scamwatch.', True, 'Reporting helps others and investigators.'))
L.review(blank('scam-signs', 'A scam often adds ___ to act now.', ['pressure', 'disclosure'], 0, 'Pressure to act now is a classic red flag.'))
L.review(mcq('scam-types', 'Phishing is…', ['A fake message that steals logins', ('A type of fish', 'Not it.'), ('An ETF', 'No.')], 0, 'It tricks you into giving details.'))
print(L.write())
