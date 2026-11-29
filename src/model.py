import csv


def loadModel():
    MODEL_FILENAME = "model.csv"
    weights = {}
    with open(MODEL_FILENAME,"r") as f:
        reader = csv.DictReader[f]
        for row in reader:
            weights[row["name"]] = float(row["value"])
    
    return weights

