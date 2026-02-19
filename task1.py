import pandas as pd
import matplotlib.pyplot as plt
marks_list = [45, 67, 78, 56, 89, 90, 34, 76, 88, 54,
              69, 73, 81, 47, 92, 60, 71, 84, 58, 77]


def load_marks():
    marks_series = pd.Series(marks_list)
    return marks_series

def calculate_statistics(marks):
    mean = marks.mean()
    median = marks.median()
    mode = marks.mode()[0]
    std_dev = marks.std()
    variance = marks.var()
    
    return mean, median, mode, std_dev, variance

def generate_charts(marks):
    plt.figure(figsize=(10,4))
    plt.subplot(1,2,1)
    plt.hist(marks, bins=5, color='skyblue', edgecolor='black')
    plt.title("Histogram of Marks")
    plt.xlabel("Marks")
    plt.ylabel("Frequency")
    plt.subplot(1,2,2)
    plt.boxplot(marks)
    plt.title("Boxplot of Marks")

    plt.tight_layout()
    plt.show()

marks = load_marks()

mean, median, mode, std_dev, variance = calculate_statistics(marks)

print("Highest Mark:", marks.max())
print("Lowest Mark:", marks.min())
print("Range:", marks.max() - marks.min())
print("Number scoring above 70:", len(marks[marks > 70]))

print("\nStatistical Values")
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
print("Standard Deviation:", std_dev)
print("Variance:", variance)

generate_charts(marks)