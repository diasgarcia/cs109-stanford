import scipy.stats as stats

# binomial random variable: n trials, probability of success p
X = stats.binom(10, 0.5)

# pmf: P(X = k)
print(X.pmf(5))   # 0.24609375000000003

# cdf: P(X <= k)
print(X.cdf(5))   # 0.623046875

# mean: E[X]
print(X.mean())   # 5.0

# variance: Var(X)
print(X.var())    # 2.5

# standard deviation
print(X.std())    # 1.5811388300841898

# sampling: draw size values from X
print(X.rvs(10))  # 10 random values from X
