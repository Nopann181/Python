import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('nilai_siswa.csv')

print("=== Informasi Dataset ===")
print(data.info())

print("\n=== 5 Data Pertama ===")
print(data.head())

print("\n=== Statistik Deskriptif ===")
print(data.describe())


print("\n=== Ukuran Pemusatan Data ===")
print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

matematika = data[data['Matpel'] == 'Matematika']
print(matematika)

indonesia = data[data['Matpel'] == 'Bahasa Indonesia']
print(indonesia)

inggris = data[data['Matpel'] == 'Bahasa Inggris']
print(inggris)

fisika = data[data['Matpel'] == 'Fisika']
print(fisika)

produktif = data[data['Matpel'] == 'Produktif']
print(produktif)

print("\n=== Nilai Maksimum dan Minimum per Matpel ===")
print(data.groupby('Matpel')['Nilai'].agg(['max', 'min']))

rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Rata-Rata Nilai per Matpel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

sns.boxplot(x='Matpel', y='Nilai', data=data)
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.show()


