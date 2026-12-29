# queue-simulation

How long do people wait at a busy bar?

I simulate one bartender serving customers, with random (exponential)
arrival gaps and service times.

![Mean wait against arrival rate](waits.png)

The results agree closely with theory, λ/(μ(μ − λ)). The mean wait is
about 1 minute at 0.5 arrivals per minute, but about 9 at 0.9.

Run with `python queue_sim.py` (needs NumPy and Matplotlib).
