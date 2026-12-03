interest = 0.025
h_per_y = 8766
capacity_factor = 0.9
n = 25

def crf(interest:float,n:int) -> float:
    """
    Calculate Capital Recovery Factor (A/P)
    """
    return (interest * (1 + interest) ** n) / ((1 + interest) ** n - 1)