import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [2, 3, 5, 1]

plt.scatter(x, y, color='blue', label='Titik')
plt.plot(x, y, color='gray', linestyle='--', label='Garis Penghubung')

plt.title('Visualisasi Titik dan Garis (Dasar)')
plt.xlabel('Sumbu X')
plt.ylabel('Sumbu Y')
plt.legend()
plt.grid(True)
plt.show()
