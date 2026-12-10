import serial
import numpy as np
import matplotlib.pyplot as plt

# PORTTI = "/dev/tty.usbmodem0010500908333"   # Mac
PORTTI = "COM7"                  # Windows

ser = serial.Serial(PORTTI, 115200, timeout=1)

matrix = []

print("Odotetaan confusion matrixia...")

while True:

    line = ser.readline().decode(errors="ignore").strip()

    if line:
        print(line)

    if line == "CM_ALKU":
        matrix = []
        continue

    if line == "CM_LOPPU":
        break

    if len(matrix) < 6:
        try:
            row = [int(x) for x in line.split(",")]
            if len(row) == 6:
                matrix.append(row)
        except:
            pass

cm = np.array(matrix)

print(cm)

plt.figure(figsize=(8, 6))
plt.imshow(cm, cmap="Blues")

plt.title("Random Forest Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("True Class")

plt.xticks(range(6), ["cp1","cp2","cp3","cp4","cp5","cp6"])
plt.yticks(range(6), ["cp1","cp2","cp3","cp4","cp5","cp6"])

for i in range(6):
    for j in range(6):
        plt.text(
            j,
            i,
            str(cm[i, j]),
            ha="center",
            va="center",
            color="black"
        )

plt.colorbar()
plt.tight_layout()
plt.show()