"""Exercise 4 — Save an ML configuration file
Create a dictionary:
config = {    "model": "Neural Network",    "learning_rate": 0.001,    "epochs": 50,    "batch_size": 32}

Create a file called:
config.json

Use json.dump() to save the dictionary into the file.

Use:
indent=4

Then print:
Configuration saved

This is a realistic ML use case because model settings are often stored in configuration files.
"""

import json

from pathlib import Path

file_path = Path(__file__).parent / "config.json"

config= {"model":"Neural Network", "learning_rate": 0.001, "epochs": 50, "batch_size": 32}

with open(file_path, "w") as file:
    json.dump(config, file, indent=4)

print("configuration saved")