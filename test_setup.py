import flask
import pandas
import numpy
import sklearn
import scapy
import mysql.connector
import joblib
from importlib.metadata import version

print("================================")
print("NetSentinel AI Setup Successful")
print("================================")

print("Flask:", version("flask"))
print("Pandas:", pandas.__version__)
print("NumPy:", numpy.__version__)
print("Scikit-learn:", sklearn.__version__)

print("All required libraries installed!")