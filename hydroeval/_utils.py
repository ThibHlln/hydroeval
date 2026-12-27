import numpy as np


def rankdata(arr, method='average'):
    n = arr.shape[0]

    # keep original indices to reorder later
    order = np.argsort(arr, axis=0)

    # sort each row
    a = np.take_along_axis(arr, order, axis=0)

    # identify start/end of each group of tied values
    start = np.vstack(
        [np.ones((1, arr.shape[1]), bool), a[1:] != a[:-1]]
    )
    end = np.vstack(
        [a[1:] != a[:-1], np.ones((1, arr.shape[1]), bool)]
    )

    # propagate first rank of each tie group (minimum rank)
    rk_min = np.maximum.accumulate(
        np.where(start, np.arange(1, n + 1)[:, np.newaxis], 0),
        axis=0
    )

    # propagate last rank of each tie group (maximum rank)
    rk_max = np.minimum.accumulate(
        np.where(end, np.arange(1, n + 1)[:, np.newaxis], n + 1)[::-1],
        axis=0
    )[::-1]

    if method == 'min':
        ranks = rk_min
    elif method == 'max':
        ranks = rk_max
    elif method == 'average':
        ranks = (rk_min + rk_max) / 2
    else:
        raise ValueError(f"unknown sorting method: {method!r}")

    # rearrange ranks to the input original order
    res = np.empty_like(ranks, dtype=float)
    np.put_along_axis(res, order, ranks, axis=0)

    # return result in the input original ndim
    return res
