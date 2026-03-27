import numpy as np
population = [4779736, 710231, 6392017, 2915918, 37253956, 5029196, 3574097, 897934]
mean_population = np.mean(population)
median_population = np.median(population)
variance_population = np.var(population)
print(f"Mean Population: {mean_population: ,.2f}")
print(f"Median Population: {median_population: ,.2f}")
print(f"Variance of Population: {variance_population: ,.2f}")