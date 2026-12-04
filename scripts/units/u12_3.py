import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Dividend discount models', 'https://www.cfainstitute.org/'), ('MIT OpenCourseWare: Finance theory', 'https://ocw.mit.edu/')]
register_concepts({'gordon': 'Gordon growth model', 'ddm-inputs': 'Required return and growth', 'ddm-sensitivity': 'Sensitivity of the model'})
register_terms({'dividend discount model': 'A valuation that treats a share as the present value of its future dividends.',
                'gordon growth model': 'A dividend discount model for dividends that grow at a steady rate forever: value = next dividend ÷ (required return − growth).',
                'required return': 'The return you need for the risk you take, often from CAPM or your own hurdle.'})

L = Lesson('12.3', 'Dividend discount model', 'Value a steady dividend payer with the Gordon growth model', sources=SRC)
L.hook(slider('gordon', 'Guess: a share pays **$2** a year forever, and you need **8%**. What is it worth?', 0, 50, 5, '2 / 0.08', 3, '$25: $2 ÷ 8%.', prefix='$'))
L.tryit(tf('gordon', 'True or false: the [[Gordon growth model]] assumes dividends grow at a steady rate forever.', True, 'That is its key simplification.'))
L.core('Value from dividends', 'The [[dividend discount model]] says a share is worth the present value of the dividends it will pay. For a dividend that grows steadily, the [[Gordon growth model]] gives: value = next year\'s dividend ÷ (required return − growth).',
       v_stat('D₁ ÷ (r − g)', 'next dividend over return minus growth'))
L.core('The inputs', 'You need the next dividend, a [[required return]] (from CAPM, say) and a long-run growth rate. Growth must be below the required return, and below the economy\'s long-run growth. Tiny changes in the inputs move the answer a lot.',
       v_steps('Next dividend D₁', 'Required return r', 'Growth g (below r)', 'Value = D₁ ÷ (r − g)'))
L.core('Handle with care', 'The model suits steady dividend payers such as utilities or banks, not companies that pay little or nothing. If r − g is small, the value explodes. Always test a range: change r and g by a percentage point each way.',
       v_compare(('Fits', ['Steady payers', 'Mature firms']), ('Does not fit', ['No dividends', 'Fast growth'])))
L.example('Worked example: Utility Co', 'Utility Co will pay **$1.50** next year. You need **9%** and expect **3%** growth. Value? Then test growth at **4%**.',
          v_steps('At 3%: 1.50 ÷ (0.09 − 0.03) = **$25.00**', 'At 4%: 1.50 ÷ (0.09 − 0.04) = **$30.00**', 'One point of growth moved value by 20%'))
L.guided(num('gordon', 'Next dividend $2, return 10%, growth 4%. Value?', '2 / (0.10 - 0.04)', '$2 ÷ 0.06 ≈ $33.33.', prefix='$', tol=0.01, hint='D₁ ÷ (r − g).'))
L.guided(num('gordon', 'Next dividend $1.20, return 8%, growth 2%. Value?', '1.2 / (0.08 - 0.02)', '$1.20 ÷ 0.06 = $20.', prefix='$', tol=0.01, hint='Same formula.'))
L.guided(num('ddm-inputs', 'This year\'s dividend is $2.00 and grows 5%. Next year\'s dividend?', '2 * 1.05', '$2.00 × 1.05 = $2.10.', prefix='$', hint='Multiply by 1.05.'))
L.guided(mcq('ddm-sensitivity', 'If growth rises closer to the required return, value…', ['Rises sharply', ('Falls', 'The denominator shrinks, so value rises.')], 0, 'r − g gets small, so value balloons.', hint='What happens to the denominator?'))
L.independent(num('gordon', 'Next dividend $3, return 9%, growth 3%. Value?', '3 / (0.09 - 0.03)', '$3 ÷ 0.06 = $50.', prefix='$', d=2))
L.independent(num('gordon', 'Next dividend $1.80, return 11%, growth 3%. Value?', '1.8 / (0.11 - 0.03)', '$1.80 ÷ 0.08 = $22.50.', prefix='$', tol=0.01, d=3))
L.independent(num('ddm-inputs', 'This year\'s dividend $1.50 grows 4%. Next year\'s?', '1.5 * 1.04', '$1.50 × 1.04 = $1.56.', prefix='$', tol=0.01, d=2))
L.apply('Test a range', 'Pick a dividend payer. Value it with growth 2%, 3% and 4%.', 'Write the three values.')
L.recap('Value = next dividend ÷ (required return − growth).', 'Growth must be below the required return.', 'Test ranges, because small changes matter.')
L.review(num('gordon', 'Next dividend $1, return 7%, growth 2%. Value?', '1 / (0.07 - 0.02)', '$1 ÷ 0.05 = $20.', prefix='$', d=1))
L.review(tf('ddm-sensitivity', 'True or false: the Gordon model is very sensitive to its inputs.', True, 'Small changes in r or g move value a lot.'))
L.review(blank('gordon', 'Gordon value = next dividend ÷ (required return − ___).', ['growth', 'tax'], 0, 'The denominator is required return minus growth.'))
L.review(mcq('gordon', 'The model suits…', ['Steady dividend payers', ('Firms paying nothing', 'No dividends to discount.'), ('Start-ups', 'Unpredictable.')], 0, 'Mature steady payers.'))
print(L.write())
