import numpy as np

def grouped_cv(values, groups):
    """Return {group: bias-corrected coefficient of variation or None}."""
    d = {}
    for v, g in zip(values, groups):
        d.setdefault(g,[]).append(v)

    def cv(values):
        n = len(values)
        if n < 2: 
            return None
        else: 
            mean = sum(values) / n
            if mean == 0:
                return None 
            std = (sum([(x-mean)**2 for x in values])/ (n-1))**0.5
            return (1 + 1/(4*n)) * std / abs(mean)

    scores = {}
    for g in d:
        scores[g] = cv(d[g])
    
    return scores 
