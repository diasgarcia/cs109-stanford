import scipy.stats as stats

# binomial: n trials, probability of success p
X = stats.binom(10, 0.5)
print(X.pmf(5))   # 0.24609375000000003

# poisson: rate lambda
X = stats.poisson(3)
print(X.pmf(2))   # 0.22404180765538775

# geometric: probability of success p
X = stats.geom(0.5)
print(X.pmf(3))   # 0.125

# normal: mean mu and standard deviation sigma (not variance!)
X = stats.norm(0, 1)
print(X.pdf(0))   # 0.3989422804014327
print(X.cdf(0))   # 0.5

# exponential: the parameter is the scale (1 / lambda), not the rate!
X = stats.expon(scale=1 / 2)
print(X.pdf(0))   # 2.0

# uniform: the second parameter is the width (b - a), not the upper bound!
X = stats.uniform(0, 10)
print(X.pdf(5))   # 0.1

# beta: shape parameters alpha and beta
X = stats.beta(2, 3)
print(X.mean())   # 0.4
