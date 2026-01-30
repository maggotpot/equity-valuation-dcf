import numpy as np

fcf = np.array([ ])
wacc = 0.064
g = 0.02

years = np.arange(1, 6)
discounted_fcf = fcf / (1 + wacc) ** years

tv = fcf[-1] * (1 + g) / (wacc - g)
discounted_tv = tv / (1 + wacc) ** 5

enterprise_value = discounted_fcf.sum() + discounted_tv
print(enterprise_value)