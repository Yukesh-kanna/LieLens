import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import re
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# Load datasets
data_fake = pd.read_csv("Fake.csv")
data_true = pd.read_csv("True.csv")

# Drop missing values
data_fake.dropna(inplace=True)
data_true.dropna(inplace=True)
# Add labels: 0 = fake, 1 = real
data_fake["label"] = 0
data_true["label"] = 1
# Merge datasets
data_merge = pd.concat([data_fake, data_true], axis=0)

# Drop unnecessary columns
data = data_merge.drop(['title', 'subject', 'date'], axis=1)

# Shuffle and reset index
data = data.sample(frac=1).reset_index(drop=True)
# Merge datasets
data_merge = pd.concat([data_fake, data_true], axis=0)

# Drop unnecessary columns
data = data_merge.drop(['title', 'subject', 'date'], axis=1)

# Shuffle and reset index
data = data.sample(frac=1).reset_index(drop=True)
# Features and labels
x = data['text']
y = data['label']

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\W', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

data['text'] = data['text'].apply(clean_text)
# Convert text into TF-IDF features
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.9, max_features=10000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)
# Train Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
model.fit(X_train_tfidf, y_train)

# Predict on test data
y_pred = model.predict(X_test_tfidf)

# Evaluate the model
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
# Real-time prediction
while True:
    user_input = input("\nEnter a news article to check (or type 'exit' to stop):\n")
    if user_input.lower() == 'exit':
        print("Exiting prediction system.")
        break

    # Convert input text to TF-IDF
    input_vector = vectorizer.transform([user_input])

    # Predict using trained model
    prediction = model.predict(input_vector)[0]
    result = "REAL" if prediction == 1 else "FAKE"
    print(f"\n🔍 The model predicts this news as: **{result}**")
    
