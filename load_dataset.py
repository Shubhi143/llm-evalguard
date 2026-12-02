import json

with open("datasets/golden_data.json", "r") as file:
    data = json.load(file)
    for item in data:
       if "test_id" in item:
           print("Test ID:", item["test_id"])
       if "question" in item:
           print("Question:", item["question"])

print("Total items in dataset:",len(data))
