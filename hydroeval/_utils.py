import numpy as np


def rankdata(arr, method):
    """Examples:

    >>> import numpy as np
    >>> array = np.array(
    ...    [[0.1, 1.1, 2.1, 3.1, 4.1, 1.1, 6.1, 7.1, 7.1, 1.1],
    ...     [0.1, 1.2, 2.1, 3.1, 4.1, 1.7, 6.1, 7.3, 7.1, 1.1],
    ...     [0.1, 1.1, 2.1, 3.1, 4.1, 1.1, 6.1, 7.7, 7.1, 1.1]]
    ... ).T
    >>> print(rankdata(array, method='average').T)
    [[ 1.   3.   5.   6.   7.   3.   8.   9.5  9.5  3. ]
     [ 1.   3.   5.   6.   7.   4.   8.  10.   9.   2. ]
     [ 1.   3.   5.   6.   7.   3.   8.  10.   9.   3. ]]
    >>> print(rankdata(array, method='min').T)
    [[ 1.  2.  5.  6.  7.  2.  8.  9.  9.  2.]
     [ 1.  3.  5.  6.  7.  4.  8. 10.  9.  2.]
     [ 1.  2.  5.  6.  7.  2.  8. 10.  9.  2.]]
    >>> print(rankdata(array, method='max').T)
    [[ 1.  4.  5.  6.  7.  4.  8. 10. 10.  4.]
     [ 1.  3.  5.  6.  7.  4.  8. 10.  9.  2.]
     [ 1.  4.  5.  6.  7.  4.  8. 10.  9.  4.]]
    >>> print(rankdata(array, method='ordinal').T)
    [[ 1  2  5  6  7  3  8  9 10  4]
     [ 1  3  5  6  7  4  8 10  9  2]
     [ 1  2  5  6  7  3  8 10  9  4]]
    """
    if method == 'ordinal':
        return np.argsort(np.argsort(arr, axis=0), axis=0) + 1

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
    ) if method in ('min', 'average') else None

    # propagate last rank of each tie group (maximum rank)
    rk_max = np.minimum.accumulate(
        np.where(end, np.arange(1, n + 1)[:, np.newaxis], n + 1)[::-1],
        axis=0
    )[::-1] if method in ('max', 'average') else None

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
