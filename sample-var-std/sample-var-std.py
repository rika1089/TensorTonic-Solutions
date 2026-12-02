import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.array(x, dtype = list)

    mean = np.mean(x)
    var = np.sum((x - mean) ** 2) / (len(x) - 1)
    std = np.sqrt(var)

    return {"variance":round(float(var),6),"standard_deviation":round(float(std),6)}
    pass