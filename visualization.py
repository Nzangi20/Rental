import matplotlib.pyplot as plt

def plot_average(data):
    data.plot(x="Name", y="Average", kind="bar")
    plt.title("Student Performance")
    plt.xlabel("Students")
    plt.ylabel("Average Score")
    plt.show()