from p_tqdm import p_map

def pfilter(filter_func, arr):
    booleans = p_map(filter_func, arr)
    return [x for x, b in zip(arr, booleans) if b]