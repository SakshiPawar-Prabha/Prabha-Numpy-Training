import numpy as np

print("NumPy Version:", np.__version__)

# 1. Random Generator and Reproducibility
print("\n1. Random Generator and Reproducibility")

rng = np.random.default_rng(seed=42)

random_values = rng.random(5)
print("Random Values:", random_values)

rng1 = np.random.default_rng(seed=42)
rng2 = np.random.default_rng(seed=42)

print("Generator 1:", rng1.random(3))
print("Generator 2:", rng2.random(3))


# 2. Random Sampling
print("\n2. Random Sampling")

rng = np.random.default_rng(10)

print("Random Float:", rng.random())
print("Random Array:", rng.random(5))
print("Random Integers:", rng.integers(1, 100, size=5))

choices = np.array(["Python", "NumPy", "Pandas", "ML"])
print("Random Choice:", rng.choice(choices, size=3))


# 3. Probability Distributions
print("\n3. Probability Distributions")

rng = np.random.default_rng(20)

print("Uniform Distribution:", rng.uniform(0, 10, 5))
print("Normal Distribution:", rng.normal(0, 1, 5))
print("Binomial Distribution:", rng.binomial(10, 0.5, 5))
print("Standard Normal:", rng.standard_normal(5))


# 4. Shuffling and Permutation
print("\n4. Shuffling and Permutation")

rng = np.random.default_rng(30)

data = np.array([10, 20, 30, 40, 50])

print("Original Array:", data)

shuffled = data.copy()
rng.shuffle(shuffled)

print("Shuffled Array:", shuffled)
print("Permutation:", rng.permutation(data))


# 5. Sampling Without Replacement
print("\n5. Sampling Without Replacement")

population = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

sample = rng.choice(population, size=5, replace=False)

print("Population:", population)
print("Random Sample:", sample)

print("\nModule 08 Completed Successfully!")