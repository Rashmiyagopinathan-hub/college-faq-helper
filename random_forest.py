
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Training examples
X_train = [
    [150, 7.0],
    [170, 7.4],
    [140, 6.8],
    [110, 4.0],
    [120, 3.8],
    [105, 4.2]
]

y_train = [
    "apple", "apple", "apple",
    "banana", "banana", "banana"
]

# Test examples
X_test = [
    [160, 7.2],
    [115, 3.9],
    [135, 4.1]
]

y_test = ["apple", "banana", "banana"]

# Create Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)

# Train model
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

correct = 0

for features, guess, real in zip(X_test, y_pred, y_test):
    if guess == real:
        correct += 1

    print(features, "guess:", guess, "| real:", real)

# Calculate accuracy
accuracy = (correct / len(y_test)) * 100

print("Score:", correct, "of", len(y_test))
print("Accuracy:", round(accuracy, 2), "%")
