import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Free cash flow valuation', 'https://www.cfainstitute.org/'), ('MIT OpenCourseWare: Finance theory', 'https://ocw.mit.edu/')]
register_concepts({'dcf-discount': 'Discounting free cash flow', 'terminal-value': 'Terminal value', 'equity-bridge': 'From enterprise value to value per share'})
register_terms({'terminal value': 'The value of all cash flows beyond the forecast years, usually estimated with a steady growth rate.',
                'net debt': 'Debt minus cash. Subtract it from enterprise value to find the value belonging to shareholders.',
                'discounted cash flow': 'A valuation that adds up the present value of forecast free cash flows and a terminal value.'})

L = Lesson('12.5', 'DCF, part 2', 'Discount free cash flow, add terminal value and reach value per share', sources=SRC)
L.hook(slider('dcf-discount', 'Guess: **$110m** of free cash flow arrives in a year. At **10%**, what is it worth today?', 0, 150, 10, '110 / 1.1', 10, '$100m: $110m ÷ 1.10.', prefix='$', suffix='m'))
L.tryit(tf('terminal-value', 'True or false: [[terminal value]] captures cash flows beyond the forecast years.', True, 'It stands in for all the years after the forecast.'))
L.core('Discount, then add', 'A [[discounted cash flow]] valuation discounts each year\'s free cash flow at the WACC, then adds a [[terminal value]] for the years after the forecast. The total is the enterprise value: what the whole business is worth.',
       v_steps('Forecast FCF each year', 'Discount at WACC', 'Add discounted terminal value', '= enterprise value'))
L.core('Terminal value', 'Terminal value = last FCF × (1 + g) ÷ (WACC − g), with g a modest long-run growth rate. It is often more than half the total value, so it is where the model is most fragile. Keep g below long-run economic growth.',
       v_stat('FCF × (1 + g) ÷ (WACC − g)', 'then discount it too'))
L.core('To value per share', 'Enterprise value belongs to lenders and owners. Subtract [[net debt]] to get equity value, then divide by the number of shares. Test a range of WACC and g, because small changes shift the answer a lot.',
       v_steps('Enterprise value', '− net debt', '= equity value', '÷ shares = value per share'))
L.example('Worked example: Coast Ltd valued', 'FCF **$100m, $110m, $120m**. WACC **9%**, terminal growth **3%**, net debt **$300m**, **100m** shares. Value per share?',
          v_steps('PV of FCF ≈ 91.7 + 92.6 + 92.7 = **$277m**; terminal = 120 × 1.03 ÷ 0.06 = 2,060 → PV **$1,591m**', 'Enterprise value ≈ **$1,868m**', 'Less net debt $300m, ÷ 100m shares ≈ **$15.68**'))
L.guided(num('dcf-discount', '$121m in two years at 10%. Present value?', '121 / 1.1^2', '$121m ÷ 1.21 = $100m.', prefix='$', suffix='m', hint='Divide by 1.10 twice.'))
L.guided(num('terminal-value', 'Final FCF $50m, growth 2%, WACC 8%. Terminal value at the end of the forecast?', '50 * 1.02 / (0.08 - 0.02)', '$50m × 1.02 ÷ 0.06 = $850m.', prefix='$', suffix='m', tol=0.5, hint='FCF × (1 + g) ÷ (WACC − g).'))
L.guided(num('equity-bridge', 'Enterprise value $1,500m, net debt $400m, 100m shares. Value per share?', '(1500 - 400) / 100', '$1,100m ÷ 100m = $11.', prefix='$', hint='Subtract net debt, then divide.'))
L.guided(mcq('terminal-value', 'Terminal value is often a large share of total value, so…', ['The terminal growth and WACC assumptions matter a lot', ('Ignore it', 'It drives the answer.')], 0, 'Test the sensitivity.', hint='If it is a big share of value…'))
L.independent(num('dcf-discount', '$133.1m in three years at 10%. Present value?', '133.1 / 1.1^3', '$133.1m ÷ 1.331 = $100m.', prefix='$', suffix='m', tol=0.1, d=2))
L.independent(num('terminal-value', 'Final FCF $80m, growth 3%, WACC 9%. Terminal value?', '80 * 1.03 / (0.09 - 0.03)', '$80m × 1.03 ÷ 0.06 ≈ $1,373m.', prefix='$', suffix='m', tol=1, d=3))
L.independent(num('equity-bridge', 'Enterprise value $2,400m, net debt $600m, 150m shares. Value per share?', '(2400 - 600) / 150', '$1,800m ÷ 150m = $12.', prefix='$', d=2))
L.independent(order('equity-bridge', 'Order the steps.', ['Forecast free cash flow', 'Discount at WACC and add terminal value', 'Subtract net debt', 'Divide by shares'], 'From cash flow to value per share.', d=2))
L.apply('Sensitivity table', 'Using the worked example, change WACC to 8% and 10%. Recompute the value per share.', 'Write both values.')
L.recap('Discount FCF at WACC and add a discounted terminal value.', 'Subtract net debt and divide by shares.', 'Test the sensitivity.')
L.review(num('dcf-discount', '$110m in a year at 10%. PV?', '110 / 1.1', '$110m ÷ 1.10 = $100m.', prefix='$', suffix='m', d=1))
L.review(tf('terminal-value', 'True or false: terminal growth should exceed long-run economic growth.', False, 'It should be modest and below it.'))
L.review(blank('equity-bridge', 'Subtract net ___ from enterprise value to get equity value.', ['debt', 'tax'], 0, 'Net debt belongs to lenders.'))
L.review(mcq('terminal-value', 'Terminal value represents…', ['Cash flows beyond the forecast years', ('Last year\'s profit', 'No.'), ('The share price', 'No.')], 0, 'The long tail.'))
print(L.write())
