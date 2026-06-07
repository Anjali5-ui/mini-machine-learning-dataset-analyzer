import numpy as np 
data = np.array([
    [18, 2, 65],
    [19, 3, 70],
    [20, 4, 75],
    [21, 5, 80],
    [21, 5, 80],
    [22, 6, 85],
    [23, 7, 90]
])
print("Dataset:")
print(data)
mean = np.std(data, axis=0)
median = np.std(data, axis=0)
minimum = np.min(data, axis=0)
maximum = np.max(data, axis=0)
normalized = (data - np.min(data, axis=0)) / (np.max(data, axis=0) - np.min(data, axis=0))
print("\nMean:")
print(mean)
print("\nMedian:")
print(median)
print("\nStandard Deviation:")
print(minimum)
print("\nMinimum Values:")
print(minimum)
print("\nMaximum Values:")
print(maximum)
print("\nNormalized Dataset:")
print(normalized)
correlation = np.corrcoef(data.T)
print("\nCorrelation Matrix:")
print(correlation)