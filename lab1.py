import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

df = sns.load_dataset('titanic')

print("--- BÀI 1: KHÁM PHÁ DỮ LIỆU ---")
print("\n1. 10 dòng dữ liệu đầu tiên:")
print(df.head(10))

print(f"\n2. Kích thước dữ liệu: {df.shape[0]} dòng, {df.shape[1]} cột")

print("\n3. Kiểu dữ liệu từng cột:")
print(df.dtypes)

print("\n4. Thống kê các thuộc tính số:")
stats = df.describe()
print(stats.loc[['mean', 'max', 'min', 'std']])

plt.figure(figsize=(14, 5))
plt.subplot(1, 2, 1)
sns.histplot(df['age'].dropna(), kde=True, color='skyblue')
plt.title('Histogram của Age (Tuổi)')
plt.xlabel('Tuổi')
plt.ylabel('Tần suất')

plt.subplot(1, 2, 2)
sns.countplot(x='class', data=df, palette='pastel')
plt.title('Bar chart của Class (Hạng vé)')
plt.xlabel('Hạng')
plt.ylabel('Số lượng')
plt.tight_layout()
plt.show()

print("\n--- BÀI 2: LÀM SẠCH DỮ LIỆU ---")
df_before = df.copy()

print("\n1. Số lượng giá trị thiếu trước khi xử lý:")
print(df.isnull().sum())

df['age'] = df['age'].fillna(df['age'].median())
df['embark_town'] = df['embark_town'].fillna(df['embark_town'].mode()[0])
if 'deck' in df.columns:
    df.drop(columns=['deck'], inplace=True)

duplicate_count = df.duplicated().sum()
print(f"\n2. Số bản ghi trùng lặp phát hiện: {duplicate_count}")
df.drop_duplicates(inplace=True)

scaler = StandardScaler()
df['fare_standardized'] = scaler.fit_transform(df[['fare']])
print("\n3. Đã chuẩn hóa cột 'fare' (Standardization).")

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
sns.boxplot(y=df_before['age'], color='salmon')
plt.title('Boxplot Age (Trước khi làm sạch)')

plt.subplot(1, 2, 2)
sns.boxplot(y=df['age'], color='lightgreen')
plt.title('Boxplot Age (Sau khi làm sạch)')
plt.tight_layout()
plt.show()

print("\n--- HOÀN THÀNH ---")
print(f"Kích thước dữ liệu cuối cùng: {df.shape}")