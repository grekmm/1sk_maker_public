def gosp_calculator(value):

    if value <= 100000:
        return 4000

    elif value <= 300000:
        return 4000 + (value - 100000) * 0.03

    elif value <= 500000:
        return 10000 + (value - 300000) * 0.025

    elif value <= 1000000:
        return 15000 + (value - 500000) * 0.02

    elif value <= 3000000:
        return 25000 + (value - 1000000) * 0.01

    elif value <= 8000000:
        return 45000 + (value - 3000000) * 0.007

    elif value <= 24000000:
        return 80000 + (value - 8000000) * 0.0035

    elif value <= 50000000:
        return 136000 + (value - 24000000) * 0.003

    elif value <= 100000000:
        return 214000 + (value - 50000000) * 0.002

    elif value > 100000000:
        return min(314000 + (value - 100000000) * 0.0015, 900000)