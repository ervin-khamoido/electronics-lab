import time

print("Starting ESP32 experiment")

for i in range(1, 6):
    print(f"Iteration {i}")
    if i < 5:
        time.sleep(1)

print("Experiment completed")