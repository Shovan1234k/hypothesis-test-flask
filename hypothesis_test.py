# hypothesis_test.py
import numpy as np
import scipy.stats as st

def hypothesis_test(n, s_x, p_u, std_value, ap, tails=1, is_population_std=True):
    """
    Perform Z-test (if n >= 30 and population std known) or T-test otherwise.

    Parameters
    ----------
    n : int
        sample size
    s_x : float
        sample mean
    p_u : float
        hypothesized population mean (mu0)
    std_value : float
        population std (if is_population_std True) else sample std
    ap : float
        alpha (level of significance), e.g., 0.05
    tails : int
        1 for one-tailed (right-tail), 2 for two-tailed
    is_population_std : bool
        True when std_value is population standard deviation

    Returns
    -------
    dict
        { "test": "Z-test"|"T-test",
          "statistic": float,
          "critical": float,
          "p_value": float,
          "reject": bool,
          "tails": int,
          "details": {...} }
    """
    if n <= 0:
        raise ValueError("n must be positive")

    # Choose test
    use_z = (n >= 30 and is_population_std)

    if use_z:
        stat = (s_x - p_u) / (std_value / np.sqrt(n))
        if tails == 1:
            critical = st.norm.ppf(1 - ap)
            p_value = 1 - st.norm.cdf(stat)   # right-tail p
            reject = stat > critical
        else:
            critical = st.norm.ppf(1 - ap/2)
            p_value = 2 * (1 - st.norm.cdf(abs(stat)))
            reject = abs(stat) > critical

        return {
            "test": "Z-test",
            "statistic": stat,
            "critical": critical,
            "p_value": p_value,
            "reject": bool(reject),
            "tails": tails,
            "details": {
                "n": n, "sample_mean": s_x, "mu0": p_u, "sigma": std_value
            }
        }

    else:
        stat = (s_x - p_u) / (std_value / np.sqrt(n))
        df = n - 1
        if tails == 1:
            critical = st.t.ppf(1 - ap, df)
            p_value = 1 - st.t.cdf(stat, df)
            reject = stat > critical
        else:
            critical = st.t.ppf(1 - ap/2, df)
            p_value = 2 * (1 - st.t.cdf(abs(stat), df))
            reject = abs(stat) > critical

        return {
            "test": "T-test",
            "statistic": stat,
            "critical": critical,
            "p_value": p_value,
            "reject": bool(reject),
            "tails": tails,
            "details": {
                "n": n, "sample_mean": s_x, "mu0": p_u, "sample_std": std_value, "df": df
            }
        }
