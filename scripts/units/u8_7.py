import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC: Financial Advisers Register', 'https://asic.gov.au/'), ('ASIC Moneysmart: Choosing a financial adviser', 'https://moneysmart.gov.au/')]
register_concepts({'advice-types': 'General versus personal advice', 'adviser-check': 'Checking an adviser', 'advice-fees': 'How advice is paid for'})
register_terms({'general advice': 'Advice that does not take your personal situation into account. It may just be information about a product.',
                'personal advice': 'Advice that considers your goals, finances and needs. The adviser must act in your best interests.',
                'afsl': 'Australian Financial Services Licence: the licence a firm needs to give financial advice.',
                'conflict of interest': 'When someone is paid more for recommending one thing, which can bias their advice.'})

L = Lesson('8.7', 'Financial advice', 'Tell general from personal advice and check an adviser on ASIC\'s register', sources=SRC)
L.hook(mcq('advice-types', 'Guess: which kind of advice takes your own goals and finances into account?', ['Personal advice', ('General advice', 'It does not consider your situation.')], 0, '[[Personal advice]] is tailored to you.'))
L.tryit(tf('adviser-check', 'True or false: you can check whether an adviser is registered with ASIC.', True, 'ASIC runs a public Financial Advisers Register you can search.'))
L.core('General versus personal', '[[General advice]] ignores your situation, like a bank\'s product tips. [[Personal advice]] looks at your goals, finances and needs, and the adviser must put your interests first. The warning on a general-advice message should say it is not personal.',
       v_compare(('General', ['Not tailored', 'Product info']), ('Personal', ['Tailored to you', 'Best interests duty'])))
L.core('Check before you trust', 'Search ASIC\'s Financial Advisers Register for the adviser\'s name, then check the firm\'s [[AFSL]]. Look for qualifications and past disciplinary actions. Be wary of anyone who is unlicensed, pressures you, or promises returns.',
       v_steps('Name on the register?', 'Firm has an AFSL?', 'Clean history?', 'No pressure or promises'))
L.core('How advice is paid', 'Advisers charge fees, may get commissions, or both. A [[conflict of interest]] arises when the pay depends on what you buy. Ask for the fees in dollars up front and what you get for them. Advice can be worth it for big decisions.',
       v_stat('Ask: how are you paid?', 'before you sign'))
L.example('Worked example: Aisha\'s adviser', 'Aisha meets an adviser charging **$3,300** for a plan. A friend says a commission-based seller would be "free". What does she check?',
          v_steps('Is the adviser on the **ASIC register**?', 'Does the firm hold an **AFSL**?', 'Compare **fees** and any commission, in dollars'))
L.guided(num('advice-fees', 'An adviser charges 0.8% a year on $250,000. Yearly fee?', '250000 * 0.008', '0.8% of $250,000 = $2,000.', prefix='$', hint='Balance × percent.'))
L.guided(num('advice-fees', 'A flat fee of $3,300 versus 1% a year on a $200,000 portfolio for 3 years. How many dollars more does the percentage fee cost?', '200000 * 0.01 * 3 - 3300', '$6,000 − $3,300 = $2,700.', prefix='$', hint='Three years of the percentage fee first.'))
L.guided(mcq('adviser-check', 'Someone promises "guaranteed 15% returns, act today". What do you do?', ['Walk away and check the register', ('Sign quickly', 'Pressure and guarantees are red flags.')], 0, 'No investment is guaranteed.', hint='Think of red flags.'))
L.guided(tf('advice-types', 'True or false: general advice is tailored to your situation.', False, 'General advice is not personal.', hint='What is missing?'))
L.independent(num('advice-fees', '1.1% a year on $180,000. Yearly fee?', '180000 * 0.011', '1.1% of $180,000 = $1,980.', prefix='$', d=2))
L.independent(sort('advice-types', 'General or personal?', ['General', 'Personal'], [('A bank\'s product brochure', 0), ('A plan built around your debts and goals', 1), ('A newsletter tip', 0), ('A meeting that records your circumstances', 1)], 'Personal advice looks at you.', d=1))
L.independent(order('adviser-check', 'Order of checks.', ['Search the ASIC register', 'Check the firm\'s AFSL', 'Ask about fees in dollars', 'Decide without pressure'], 'Verify, then ask, then decide.', d=2))
L.apply('Run a check', 'Pick any adviser or firm you have seen advertised. Search ASIC\'s register for them.', 'Write: registered or not?')
L.recap('General advice is not about you. Personal advice is.', 'Check the ASIC register and AFSL.', 'Ask how the adviser is paid.')
L.review(num('advice-fees', '0.5% a year on $100,000. Fee?', '100000 * 0.005', '0.5% of $100,000 = $500.', prefix='$', d=1))
L.review(tf('adviser-check', 'True or false: guaranteed high returns are a red flag.', True, 'No legitimate adviser guarantees returns.'))
L.review(blank('advice-types', 'Advice that ignores your situation is ___ advice.', ['general', 'personal'], 0, 'General advice ignores your situation.'))
L.review(mcq('advice-fees', 'A conflict of interest arises when…', ['Pay depends on what you buy', ('The adviser is licensed', 'Not a conflict.'), ('You ask questions', 'Good practice.')], 0, 'Commission can bias advice.'))
print(L.write())
