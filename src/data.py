# extract data 
import csv

def getTrainingData():
    DATA_FILENAME = "trainingdata.csv"
    features = []
    results = []
    with open(DATA_FILENAME,"r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            features.append([
                [int(row["urgent"]),
                int(row["credentials"]),
                int(row["links"]),
                int(row["threats"]),
                int(row["exclamations"]),
                int(row["capitals"]),
                int(row["wordcount"])]
                ])
            results.append(int(row["phishing"]))

    return features, results


