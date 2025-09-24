import numpy as np
from scipy.special import expit
from sklearn.preprocessing import StandardScaler, MinMaxScaler, MaxAbsScaler
import matplotlib.pyplot as plt

# np.random.seed(42)

# num_samples = 500
mu1 = np.array([177, 85])
mu2 = np.array([163, 70])
covariance_matrix = np.array([[10, 8], [8, 15]])
# print(len(labels))


def draw(x1, x2):
    ln = plt.plot(x1, x2, '-')
    plt.pause(0.001)
    ln[0].remove()


def sigmoid(z):
    # z = np.clip(z, -500, 500)
    # sig = expit(z)
    sig = 1/(1+ np.exp(-z))
    return sig

def calculate_error(line_parameters, points, y):
    m = points.shape[0]
    p = sigmoid(points @ line_parameters)
    epsilon = 1e-15
    p = np.clip(p, epsilon, 1 - epsilon)
    cross_entropy = -(1/m) * (np.log(p).T @ y + np.log(1-p).T @ (1-y))
    return cross_entropy

def gradient_descent(line_parameters, points, y, alpha):
    m = points.shape[0]
    for i in range(2000):
        p = sigmoid(points @ line_parameters)
        gradient = (points.T @ (p - y)) * (alpha/m)
        line_parameters = line_parameters - gradient
        w1 = line_parameters.item(0)
        w2 = line_parameters.item(1)
        b = line_parameters.item(2)
        x1 = np.array([points[:, 0].min(), points[:, 0].max() ])
        x2 = - (b / w2) + (x1 * (- w1 / w2))
        print(calculate_error(line_parameters, points, y))

        # x1 = np.array([class_0_data[:, 0].min(), class_0_data[:, 0].max()])
        # x2 = -b / w2 + (x1 * (-w1 / w2))

# Plot the line
        # ax.plot(x1, x2, color='g', label='Classifier Line')
        # draw (x1, x2)
        # Visualization code here (if needed)
    ax.plot(x1, x2, color='g', label='Classifier Line')


n_pts = 100
class_0_data = np.random.multivariate_normal(mu1, covariance_matrix, n_pts)
class_1_data = np.random.multivariate_normal(mu2, covariance_matrix, n_pts)

# Standardize features (feature scaling)
scaler = StandardScaler()
class_0_data = scaler.fit_transform(class_0_data)
class_1_data = scaler.fit_transform(class_1_data)

np.random.seed(0)
bias = np.ones((n_pts*2,1))
labels_0 = np.zeros(n_pts)
labels_1 = np.ones(n_pts)
data = np.vstack((class_0_data, class_1_data))
print(data.shape)
# print(bias)

all_points = np.hstack((data, bias))
print(all_points.shape)

y = np.array([np.zeros(n_pts), np.ones(n_pts)]).reshape(n_pts*2, 1)
# print(y)
line_parameters = np.matrix([np.zeros(3)]).T*0.1
print(y.shape)


_, ax = plt.subplots(figsize=(4, 4))
ax.scatter(class_0_data[:, 0], class_0_data[:, 1], color='r')
ax.scatter(class_1_data[:, 0], class_1_data[:, 1], color='b')

# x1 = np.array([all_points[:, 0].min(), all_points[:, 0].max() ])


gradient_descent(line_parameters, all_points, y, 0.9)


# labels = np.concatenate((labels_0, labels_1), axis=0)
# y = labels.reshape(n_pts*2, 1)
ax.set_xlabel('Feature 1')
ax.set_ylabel('Feature 2')
ax.legend()

# Show the plot
plt.show()
# print(y)
