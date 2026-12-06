
def best_slope(xs, ys):
    numerator = 0
    denominator = 0

    for i in range(len(xs)):
        numerator += xs[i] * ys[i]
        denominator += xs[i] ** 2

    if denominator == 0:
        return 0

    slope = numerator / denominator

    return slope
