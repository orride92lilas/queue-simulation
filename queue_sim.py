import numpy as np
import matplotlib.pyplot as plt

def mean_wait(lam, mu=1.0, n=100_000, seed=1, servers=1):
    rng = np.random.default_rng(seed)
    gaps = rng.exponential(1/lam, n)
    services = rng.exponential(1/mu, n)
    arrivals = np.cumsum(gaps)
    waits = np.zeros(n)
    free_at = [0.0] * servers  

    for i in range(n):
        k = free_at.index(min(free_at))
        start = max(arrivals[i], free_at[k])
        waits[i] = start - arrivals[i]
        free_at[k] = start + services[i]

    return waits.mean()

mu = 1.0
lams = np.linspace(0.1, 0.9, 9)
simulated = [mean_wait(lam, mu) for lam in lams]
theory = lams / (mu * (mu - lams))

runs = np.array([[mean_wait(lam, mu, seed=s) for s in range(10)]
                 for lam in lams])
plt.errorbar(lams, runs.mean(axis=1), yerr=runs.std(axis=1),
             fmt="o", capsize=3, label="One bartender")
plt.plot(lams, theory, color="red", linestyle="--", label="Theory")
plt.xlabel("Arrival rate (customers per minute)")
plt.ylabel("Mean wait in queue (minutes)")
two = [mean_wait(lam, mu, servers=2) for lam in lams]
plt.scatter(lams, two, label="Two bartenders")
plt.legend()
plt.savefig("waits.png")
plt.show()