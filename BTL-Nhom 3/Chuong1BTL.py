# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# from wordcloud import WordCloud
# import re # Import module xử lý biểu thức chính quy

# # --- Chuẩn bị dữ liệu ---
# # Giả định bạn có một file CSV tên là 'train.csv' với 2 cột: 'sms' (nội dung tin nhắn) và 'label' (0 cho ham, 1 cho spam)
# # Nếu file của bạn có tên khác hoặc cấu trúc khác, vui lòng điều chỉnh dòng dưới đây.
# try:
#     df = pd.read_csv('train.csv')
# except FileNotFoundError:
#     print("Lỗi: Không tìm thấy file 'train.csv'. Vui lòng đảm bảo file đã được tải lên và đặt đúng thư mục.")
#     exit() # Thoát nếu không tìm thấy file

# # Đảm bảo cột 'label' có kiểu dữ liệu phù hợp (ví dụ: int)
# df['label'] = df['label'].astype(int)

# # Đổi tên cột cho dễ đọc hơn (tùy chọn)
# df.rename(columns={'sms': 'message', 'label': 'is_spam'}, inplace=True)

# # Ánh xạ nhãn số sang nhãn văn bản để dễ hiểu hơn trong biểu đồ
# label_map = {0: 'Ham', 1: 'Spam'}
# df['label_text'] = df['is_spam'].map(label_map)

# # --- 1. Trực quan hóa dữ liệu đầu vào (EDA) ---

# # --- 1.1. Tần suất nhãn: Biểu đồ cột (bar chart) ---
# print("--- 1.1. Tần suất nhãn ---")
# plt.figure(figsize=(8, 6))
# sns.countplot(data=df, x='label_text', palette='viridis')
# plt.title('Tần suất tin nhắn Ham và Spam')
# plt.xlabel('Loại tin nhắn')
# plt.ylabel('Số lượng')
# plt.show()

# # Kiểm tra xem dữ liệu có cân bằng hay không
# label_counts = df['label_text'].value_counts()
# print(f"Số lượng tin nhắn Ham: {label_counts.get('Ham', 0)}")
# print(f"Số lượng tin nhắn Spam: {label_counts.get('Spam', 0)}")
# if abs(label_counts.get('Ham', 0) - label_counts.get('Spam', 0)) / (label_counts.get('Ham', 0) + label_counts.get('Spam', 0)) < 0.2:
#     print("Dữ liệu khá cân bằng.")
# else:
#     print("Dữ liệu có vẻ mất cân bằng, cần xem xét kỹ hơn.")
# print("-" * 30)



########################################################################
# import pandas as pd

# # Load the dataset
# df = pd.read_csv('train.csv')

# # Rename columns for clarity
# df.columns = ['sms', 'label']

# # Add a new column for the length of each SMS message
# df['length'] = df['sms'].apply(len)

# # Map labels to more descriptive names
# df['label'] = df['label'].map({0: 'ham', 1: 'spam'})

# # Calculate descriptive statistics for each group
# descriptive_stats = df.groupby('label')['length'].describe()

# print(descriptive_stats)


# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# from collections import Counter
# import re

# # Load the dataset
# df = pd.read_csv('train.csv')
# df.columns = ['sms', 'label']
# df['label'] = df['label'].map({0: 'ham', 1: 'spam'})

# # Function to clean and tokenize text
# def process_text(text):
#     # Remove punctuation, numbers and convert to lowercase
#     text = re.sub('[^a-zA-Z]', ' ', text)
#     text = text.lower()
#     words = text.split()
#     return words

# # Separate messages by label
# spam_messages = df[df['label'] == 'spam']['sms'].apply(process_text)
# ham_messages = df[df['label'] == 'ham']['sms'].apply(process_text)

# # Flatten the list of words and count frequency
# # This is the corrected line
# all_spam_words = [word for sublist in spam_messages for word in sublist]
# all_ham_words = [word for sublist in ham_messages for word in sublist]

# spam_word_counts = Counter(all_spam_words)
# ham_word_counts = Counter(all_ham_words)

# # Get top 15 most common words
# top_15_spam_words = spam_word_counts.most_common(15)
# top_15_ham_words = ham_word_counts.most_common(15)

# # Convert to DataFrame for easier plotting
# spam_df = pd.DataFrame(top_15_spam_words, columns=['Word', 'Frequency'])
# ham_df = pd.DataFrame(top_15_ham_words, columns=['Word', 'Frequency'])

# # --- Create the plots ---
# sns.set_style("whitegrid")
# plt.figure(figsize=(15, 6))

# # Plot for Spam
# plt.subplot(1, 2, 1)
# sns.barplot(x='Frequency', y='Word', data=spam_df, palette='viridis')
# plt.title('Top 15 Common Words in Spam Messages', fontsize=14)
# plt.xlabel('Frequency', fontsize=12)
# plt.ylabel('Word', fontsize=12)

# # Plot for Ham
# plt.subplot(1, 2, 2)
# sns.barplot(x='Frequency', y='Word', data=ham_df, palette='plasma')
# plt.title('Top 15 Common Words in Ham Messages', fontsize=14)
# plt.xlabel('Frequency', fontsize=12)
# plt.ylabel('Word', fontsize=12)

# plt.tight_layout()
# plt.show()


# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# from sklearn.feature_extraction.text import TfidfVectorizer

# # Load the dataset
# df = pd.read_csv('train.csv')
# df.columns = ['sms', 'label']
# df['label'] = df['label'].map({0: 'ham', 1: 'spam'})

# # Select a small subset for demonstration (e.g., first 20 messages)
# subset_df = df.head(20)

# # Initialize TF-IDF Vectorizer
# # max_features: Giới hạn số lượng từ vựng lớn nhất được xem xét.
# # stop_words='english': Loại bỏ các từ phổ biến trong tiếng Anh (như 'the', 'is', 'a').
# tfidf_vectorizer = TfidfVectorizer(max_features=100, stop_words='english')

# # Fit and transform the text data
# tfidf_matrix = tfidf_vectorizer.fit_transform(subset_df['sms'])

# # Convert TF-IDF matrix to a dense array for heatmap
# tfidf_dense = tfidf_matrix.todense()

# # Get feature names (words)
# feature_names = tfidf_vectorizer.get_feature_names_out()

# # Create a DataFrame for heatmap
# tfidf_df = pd.DataFrame(tfidf_dense, columns=feature_names)
# tfidf_df['label'] = subset_df['label'].values # Add label for context

# # Plotting the heatmap
# # We'll use a subset of columns to make the heatmap readable.
# # Select first 10 features (words) and the label column.
# columns_to_plot = list(tfidf_df.columns[:10]) + ['label']
# heatmap_data = tfidf_df[columns_to_plot]

# plt.figure(figsize=(12, 8))
# sns.heatmap(heatmap_data.set_index('label').T, cmap='viridis', annot=False) # annot=True if you want to see values, but it gets crowded
# plt.title('Heatmap of TF-IDF Values for Sample Messages', fontsize=16)
# plt.xlabel('Message Index (Sample)', fontsize=12)
# plt.ylabel('Words (TF-IDF)', fontsize=12)
# plt.show()
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('train.csv')
df.columns = ['sms', 'label']
df['label'] = df['label'].map({0: 'ham', 1: 'spam'})

# Initialize TF-IDF Vectorizer
# max_features: Giới hạn số lượng từ vựng.
# stop_words='english': Loại bỏ stop words.
tfidf_vectorizer = TfidfVectorizer(max_features=1000, stop_words='english') # Increased features for better PCA

# Fit and transform the text data
tfidf_matrix = tfidf_vectorizer.fit_transform(df['sms'])

# Apply PCA
# n_components: Số chiều muốn giảm xuống (ở đây là 2 cho biểu đồ 2D).
pca = PCA(n_components=2)
principal_components = pca.fit_transform(tfidf_matrix.toarray()) # .toarray() to convert sparse matrix to dense

# Create a DataFrame for the PCA results
pca_df = pd.DataFrame(data = principal_components, columns = ['principal component 1', 'principal component 2'])
pca_df['label'] = df['label'].values # Add the original labels

# Plotting the PCA results
plt.figure(figsize=(10, 7))
sns.scatterplot(x='principal component 1', y='principal component 2', hue='label', data=pca_df, palette=['blue', 'red'], s=20) # s is marker size
plt.title('PCA of TF-IDF Features (2 Components)', fontsize=16)
plt.xlabel('Principal Component 1', fontsize=12)
plt.ylabel('Principal Component 2', fontsize=12)
plt.grid(True)
plt.show()

# Optional: PCA for 3D visualization (requires a 3D plotting library)
# from mpl_toolkits.mplot3d import Axes3D
# pca_3d = PCA(n_components=3)
# principal_components_3d = pca_3d.fit_transform(tfidf_matrix.toarray())
# pca_df_3d = pd.DataFrame(data = principal_components_3d, columns = ['PC1', 'PC2', 'PC3'])
# pca_df_3d['label'] = df['label'].values

# fig = plt.figure(figsize=(10, 7))
# ax = fig.add_subplot(111, projection='3d')
# targets = ['ham', 'spam']
# colors = ['blue', 'red']
# for target, color in zip(targets,colors):
#     indicesToKeep = pca_df_3d['label'] == target
#     ax.scatter(pca_df_3d.loc[indicesToKeep, 'PC1'],
#                pca_df_3d.loc[indicesToKeep, 'PC2'],
#                pca_df_3d.loc[indicesToKeep, 'PC3'],
#                c = color,
#                s = 50)
# ax.legend(targets)
# ax.grid()
# plt.title('3D PCA of TF-IDF Features', fontsize=16)
# ax.set_xlabel('Principal Component 1', fontsize=12)
# ax.set_ylabel('Principal Component 2', fontsize=12)
# ax.set_zlabel('Principal Component 3', fontsize=12)
# plt.show()