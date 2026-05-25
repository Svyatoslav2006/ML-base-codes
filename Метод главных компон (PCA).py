import numpy  as np

SIZE = 1000
np.random.seed(123)
x = np.random.normal(size=SIZE)     # генерируем x[i]
y = np.random.normal(size=SIZE)     # и y[i]
z = (x + y) / 2                     # среднее арифм. от x, y

F = np.vstack([x, y, z])                                        # объудиняем все значения в матрицу
FF = 1 / SIZE * F @ F.T                                         # вычисление матрицы грамма
L, W = np.linalg.eig(FF)                                        # вычисл. собств. чисел и векторов матрицы FF
WW = sorted(zip(L, W.T), key=lambda lx: lx[0], reverse=True)    # сортируем собств. векторы по убыванию собств. чисел
WW = np.array([w[1] for w in WW])                               # выделяем собств. векторы

print(sorted(L, reverse=True))      # выведем сортированные по убыванию собств. числа