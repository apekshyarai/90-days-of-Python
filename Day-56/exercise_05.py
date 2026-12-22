"""Exercise 5 — Read the configuration back
Using the config.json created in Exercise 4:

Read it using:
json.load()

Then print:
Model: Neural Network
Learning rate: 0.001
Epochs: 50
Batch size: 32

Do not manually rewrite the values. Read them from the loaded dictionary.
"""

import json 
from pathlib import Path

file_path = Path(__file__).parent / "config.json"

with open(file_path, "r") as file:
    config= json.load(file)

print("Model:", config["model"])
print("Learning rate:", config["learning_rate"])
print("Epochs:", config["epochs"])
print("Batch size:", config["batch_size"])