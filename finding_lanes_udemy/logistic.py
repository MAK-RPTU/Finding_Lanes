import numpy as np
from scipy.special import expit
import matplotlib.pyplot as plt


def draw(x1, x2):
    ln = plt.plot(x1, x2, '-')
    plt.pause(0.0001)
    ln[0].remove()


def sigmoid(score):
    sig = 1/(1+ np.exp(-score))
    return sig

def calculate_error(line_parameters, points, y):
    m = points.shape[0]
    # print("m shape: ", m)
    p = sigmoid(points*line_parameters)
    # print(p)
    epsilon = 1e-15
    p = np.clip(p, epsilon, 1 - epsilon)# A small value to prevent Nan issues
    cross_entropy=-(1/m)*(np.log(p).T*y + np.log(1-p).T*(1-y))
    # print(cross_entropy)
    return cross_entropy

def gradient_descent(line_parameters, points, y, alpha):#alpha is learning rate. Gradient descent better classify our data
    m = points.shape[0]
    for i in range(2000): #the more we increase the number of iterations the better classify we get our data
        p = sigmoid(points*line_parameters)
        gradient = (points.T * (p - y))*(alpha/m)
        # print("gradient: ", gradient)
        line_parameters = line_parameters - gradient
        w1 = line_parameters.item(0)
        w2 = line_parameters.item(1)
        b = line_parameters.item(2)
        x1 = np.array([points[:, 0].min(), points[:, 0].max() ])
        x2 = - (b / w2) + (x1 * (- w1 / w2))
        print(calculate_error(line_parameters, points, y))
        draw (x1, x2) #Rather than drawing line at the end of for loop the above command draws it for every iteration of for loop
    print(w1)
    print(w2)
    print(b)

#For gradient descent
n_pts = 100
np.random.seed(0)
bias = np.ones(n_pts)
top_region = np.array([np.random.normal(10, 2, n_pts), np.random.normal(12, 2, n_pts), bias]).T #take transpose
bottom_region = np.array([np.random.normal(5, 2, n_pts), np.random.normal(6, 2, n_pts), bias]).T #take transpose
all_points = np.vstack((top_region, bottom_region))
y = np.array([np.zeros(n_pts), np.ones(n_pts)]).reshape(n_pts*2, 1)

# mu1 = np.array([177, 85])
# mu2 = np.array([163, 70])
# covariance_matrix = np.array([[10, 8], [8, 15]])
# n_pts = 250
# np.random.seed(0)
# bias = np.ones((n_pts*2,1))
# class_0_data = np.random.multivariate_normal(mu1, covariance_matrix, n_pts)
# class_1_data = np.random.multivariate_normal(mu2, covariance_matrix, n_pts)
# labels_0 = np.zeros(n_pts)
# labels_1 = np.ones(n_pts)
# # #
# data = np.vstack((class_0_data, class_1_data))
# all_points = np.hstack((data, bias))

# all_points = np.vstack((class_0_data, class_1_data))
#
# labels = np.concatenate((labels_0, labels_1), axis=0)
# y = labels.reshape(n_pts*2, 1)
# y = np.array([np.zeros(n_pts), np.ones(n_pts)]).reshape(n_pts*2, 1)  #the above two commands are also similar to this one.

# print(y)


line_parameters = np.matrix([np.ones(3)]).T*0.00001
# line_parameters = np.matrix([w1, w2, b]).T
# x1 = np.array([bottom_region[:, 0].min(), top_region[:, 0].max() ])
# x2 = - b / w2 + (x1 * (- w1 / w2))
# linear_combination = all_points*line_parameters
# probabilities = sigmoid(linear_combination)
# y = np.array([np.zeros(n_pts), np.ones(n_pts)]).reshape(n_pts*2, 1)
# print(y)
#
_, ax = plt.subplots(figsize=(4, 4))
ax.scatter(top_region[:, 0], top_region[:, 1], color='r')
ax.scatter(bottom_region[:, 0], bottom_region[:, 1], color='b')
# gradient_descent(line_parameters, all_points, y, 0.06)
# draw(x1, x2)


# np.random.seed(0)
# line_parameters = np.matrix(np.random.rand(3, 1) * 0.01)
# _, ax = plt.subplots(figsize=(5, 5))
# plt.scatter(class_0_data[:, 0], class_0_data[:, 1], c='blue', marker='o', label='Class 0 (y=0)')
# plt.scatter(class_1_data[:, 0], class_1_data[:, 1], c='red', marker='o', label='Class 1 (y=1)')
# print(line_parameters.shape)
# print(all_points.shape)
# print(y.shape)

# Making the learning rate more large or too small leads to divergence
gradient_descent(line_parameters, all_points, y, 0.01)


plt.show()
#Since we can see the line that better classifies our data lies a bit more in the centre so
#here comes cross entropy to get a better classification line

#Cross entropy
print(calculate_error(line_parameters, all_points, y))

# After selecting the cells press Shift + M to merge the cells
