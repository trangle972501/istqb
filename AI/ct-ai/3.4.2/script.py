"""
    Example AND: Perceptron learn rule: Only output 1 when Input A and Input B is 1
    |Input A| Input B| Input C|
    | 0     | 0      | 0     |
    | 0     | 1      | 0     |
    | 1     | 0      | 0     |
    | 1     | 1      | 1     |
"""
X = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]
y = [0,0,0,1]

#Initial values
w1= 0
w2 = 0
bias = 0

learning_rate = 1
epochs = 5

for epoch in range(epochs):
    total_error = 0
    print(f"\n Epoch {epoch + 1}")

    for inputs, target in zip(X, y):
        x1, x2 = inputs

        #Calculate weighted sum
        z = (
            x1 * w1 + x2 * w2 + bias
        )

        #Step activation funxtion
        prediction = 1 if z > 0 else 0

        #Calculate error
        error = target - prediction

        #Update weights
        w1 = w1 + learning_rate * error * x1
        w2 = w2 + learning_rate * error * x2

        # Update bias
        bias = bias + learning_rate * error
        total_error += abs(error)

        print(
            f"Inputs: {inputs}, Prediction: {prediction}, Target: {target}, Weights: [{w1}, {w2}], Bias: {bias}"
        )
    print(f"Total Error: {total_error}")
    # Stop if error is zero 
    if total_error == 0:
        print("\n Training completed")
        break

# ============================================================
# Test model after completing training
# ============================================================
print(f"\n=======Final model==========:")
print(f"w1={w1}")
print(f"w2={w2}")
print(f"Bias={bias}")
print(f"\nPredictions:")
for inputs in X:
    x1, x2 = inputs
    z = (x1*w1 + x2*w2 + bias)
    prediction = 1 if z > 0 else 0
    print(f"Inputs: {inputs}, => Prediction: {prediction}")