
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.datasets import load_digits

# Load handwritten digits dataset
data = load_digits()

X = data.data
y = data.target

# Display the first handwritten digit
pic = data.images[0]

print("This is how our computer sees handwriting:\n")

for row in pic:
    line = ""
    for pix in row:
        if pix > 10:
            line += "@"
        elif pix < 5:
            line += ","
        else:
            line += "."
    print(line)

# Split dataset into training and testing sets
X_train, X_test, Y_train, Y_test = train_test_split(
    X, y, test_size=0.2, random_state=23
)

# Create and train KNN model
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, Y_train)

# Evaluate model
acc = model.score(X_test, Y_test)

print("\nModel Accuracy:", round(acc * 100, 2), "%")

# Predict first 10 digits
predictions = model.predict(X[:10])

print("\nFirst 10 Predictions:", predictions)
print("Actual Labels:       ", y[:10])
