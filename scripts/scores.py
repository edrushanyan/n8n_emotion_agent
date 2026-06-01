import pandas as pd
from sklearn.metrics import classification_report, accuracy_score

df = pd.read_csv('Thesis_Results_Framework.csv', skipinitialspace=True, engine='python')

allowed_emotions = ['Anger', 'Joy', 'Frustration', 'Confusion', 'Excitement', 'Disappointment', 'Neutral']
df = df[df['Real_Emotion'].isin(allowed_emotions)]

y_pred = df['Final_Emotion'].tolist()
y_true = df['Real_Emotion'].tolist()

accuracy = accuracy_score(y_true, y_pred)
print(f'Overall Accuracy: {accuracy * 100:.2f}%')

report = classification_report(y_true, y_pred, labels=allowed_emotions, zero_division=0)
print("Detailed Classification Report:")
print(report)