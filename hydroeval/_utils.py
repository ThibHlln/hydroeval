import numpy as np


def rankdata(arr, method='average'):
    # inspired by https://stackoverflow.com/a/14672797
    _, inv, counts = np.unique(
        arr, return_inverse=True, return_counts=True
    )

    if method == 'max':
        return (np.cumsum(counts))[inv]
    elif method == 'min':
        return (np.cumsum(counts) - counts + 1)[inv]
    elif method == 'average':
        rk_max = (np.cumsum(counts))[inv]
        rk_min = (np.cumsum(counts) - counts + 1)[inv]
        return (rk_max + rk_min) / 2
