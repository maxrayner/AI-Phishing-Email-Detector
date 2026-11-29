## ML Phishing Email Detector Plan

# Goal
My goal is to develop a cybersecurity tool capable of analysing email screenshots and estimating the probability that an email is a phishing attempt using a neural network implemented from scratch. Eventually, this project will consist of inputting a screenshot or image which OCR will extract the characters which then will be converted into number form for a neural network to use. I will use multiple different features to detect to increase the reliability by using multiple input features and hidden layers to improve classification performance.

# Stages (rough overview)
Stage 1 -> Build a neural network from scratch capable of training, saving, loading and making predictions using CSV data
Stage 2 -> Expand the network to support multiple inputs and hidden layers to improve classification performance
Stage 3 -> Create a dataset of phishing indicators and train the model to distinguish between legitimate and malicious emails
Stage 4 -> Implement OCR to extract text from screenshots of emails
Stage 5 -> Develop a feature extraction system to convert extracted text into inputs suitable for the neural network
Stage 6 -> Integrate OCR and the neural network into a complete phishing detection system that outputs a phishing probability and explains potential warning signs

# Python design

Neural Network
- getTrainingData() (will get extract data from the csv files into lists for the model to be trained)
- trainModel() (will train the model using the extracted data)
- predict() (will use the trained model to predict if the email is likely a phishing attempt)
- saveModel() (save the weights, biases and any other information related to the model to a csv file)
- loadModel() (will extract the weights, biases and any other information related to the model to a csv file)
- sigmoid()

OCR + Features
- extractText() (will extract the text from the screenshot/image)
- extractFeatures() (find the features from the text that either show the screenshot/image is a phishing email/message or not)
- normaliseInputs() (change the inputs from text to numbers so the neural network can understand)

Evaluation
- evaluateModel() (report if there are any possible false positives)

Program
- main() (will incorporate all of the other functions)

Features:
-  Urgent language (compare with a dictionary)
-  Credential requests (same as above)
-  Links
-  Threat language (blocked, suspended etc)
-  Exclamation marks (signals urgency)
-  Capital words
-  Word count (phishing emails normally short)
-  (maybe eventually add something that can evaluate the link that they send to see if there are any obvious tampers)

i1 = urgent
i2 = credentials
i3 = links
i4 = threats
i5 = exclamations
i6 = capitals
i7 = wordcount

