import numpy as np


def render_DT(arr):

    arr = np.sort(arr.T)
    arr = np.sort(arr.T).T
    arr = np.array([row[::-1] for row in arr])

    return arr


def render1_DT(arr):
    arr = -1 * arr
    arr = np.sort(arr.T)
    arr = np.sort(arr.T)
    arr = abs(arr).T
    arr = np.array([row[::-1] for row in arr])

    return arr


def render_curve(arr, arr1):
    arr1 = render_DT(arr1)
    arr = render_DT(arr)
    arr[-1] = arr1[-1]
    arr = -1*np.sort(-1 *temp(arr.T).T)
    return arr


def temp(array):
    final = []
    for i in range(array.shape[0]):
        row = array[i]
        val = row[-1]
        if np.max(row) != val:
            dif = np.max(row) - val
            row[:-1] = row[:-1] - dif * 2
        final.append(row)
    return np.array(final)


def render1_curve(arr, arr1):
    arr1 = render1_DT(arr1)
    arr = render1_DT(arr)
    arr[-1] = arr1[-1]
    arr = np.sort(temp1(arr.T).T)
    return arr


def temp1(array):
    final = []
    for i in range(array.shape[0]):
        row = array[i]
        val = row[-1]
        if np.min(row) != val:
            dif = val - np.min(row)
            row[:-1] = row[:-1] + dif * 2
        final.append(row)
    return np.array(final)
