import math
from scipy.stats import norm

def pop_long_put(S0, K, premium, sigma, T, r=0.0):
    X = K - premium
    if X <= 0: return 0.0
    if sigma <= 0 or T <= 0: return 1.0 if S0 < X else 0.0
    z = (math.log(X/S0) - (r - 0.5*sigma*sigma)*T) / (sigma*math.sqrt(T))
    return float(norm.cdf(z))
