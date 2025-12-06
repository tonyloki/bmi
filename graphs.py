import matplotlib.pyplot as plt

def show_bmi_graph(records):
    if len(records) == 0:
        return False  # No data

    bmi_values = [row[0] for row in records]

    plt.plot(bmi_values, marker='o')
    plt.title("BMI Trend History")
    plt.xlabel("Entry Number")
    plt.ylabel("BMI Value")
    plt.grid(True)
    plt.show()
    return True
