import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("results/model_comparison.csv")

plt.figure(figsize=(9, 5))
bars = plt.bar(data["Model"], data["Accuracy"])

plt.title("Model Accuracy Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("Accuracy (%)")
plt.ylim(90, 100)
plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.1,
        f"{bar.get_height():.2f}%",
        ha="center"
    )

plt.tight_layout()
plt.savefig("results/model_accuracy_comparison.png", dpi=300)
print("Grafik berhasil dibuat!")
