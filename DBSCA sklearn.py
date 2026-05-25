from sklearn.cluster import DBSCAN
import numpy as np

# Евклидово расстояние
def dist(x1, x2):
    return np.sqrt(np.sum((np.array(x1) - np.array(x2)) ** 2))

X = np.array([[1, 2], [2, 2], [2, 3],
              [8, 7], [8, 8], [25, 80]])
eps = 3

clustering = DBSCAN(eps=eps, min_samples=2).fit(X)
clustering.labels_
clustering

print(f"\nРадиус окружности eps: {eps}")

k = 1
print(f"\nКластер {k}:")
for i in range(1, len(X)):
    d = dist(X[0], X[i])
    if d > eps:
        print(f"\nКластер {k + 1}")
        k += 1
    print(f"{X[0]} ---{dist(X[0], X[i])}--- {X[i]}")
    X[0] = X[i]

print("\nМетки кластеров:", clustering.labels_)
print("\nОбъект кластеризации:", clustering)
print("\nИндексы точек ядра:", clustering.core_sample_indices_)
print("\nКомпоненты (точки ядра):\n", clustering.components_, "\n")