hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 40, 50, 55, 60, 65, 70, 78]


def average(values):
    return sum(values) / len(values)

def train_model(x, y):
    x_mean = average(x)
    y_mean = average(y)

    numerator = 0
    denominator = 0

    for i in range(len(x)):
        numerator += (x[i] - x_mean) * (y[i] - y_mean)
        denominator += (x[i] - x_mean) ** 2

    slope = numerator / denominator
    intercept = y_mean - slope * x_mean

    return slope, intercept

m, b = train_model(hours, marks)

def predict(hour):
    return m * hour + b

study_hours = float(input("Enter hours studied: "))
predicted_marks = predict(study_hours)

print("Predicted marks:", round(predicted_marks, 2))
