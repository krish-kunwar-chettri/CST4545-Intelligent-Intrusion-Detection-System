# Import required libraries
import socket
import pandas as pd
import json
import os

# Define the path to the test dataset
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEST_DATA_PATH = os.path.join(BASE_DIR, "datasets", "Test.csv")

# Load the test dataset
test_data = pd.read_csv(TEST_DATA_PATH)

# Separate input features and actual labels
X_test = test_data.drop(columns=["label", "attack_type"])
y_test = test_data["label"]

# Select five test records: three attacks and two normal records
attack_indices = y_test[y_test == 1].index[:3].tolist()
normal_indices = y_test[y_test == 0].index[:2].tolist()

selected_indices = attack_indices + normal_indices

# Configure server connection
HOST = "127.0.0.1"
PORT = 5000

# Send each selected record to the server
for record_index in selected_indices:

    # Convert the selected record into a dictionary
    traffic_record = json.loads(
        X_test.iloc[record_index].to_json()
    )

    # Get the actual classification
    actual_label = int(y_test.iloc[record_index])

    if actual_label == 1:
        actual_result = "ATTACK"
    else:
        actual_result = "NORMAL"

    print(f"\nTesting record: {record_index}")
    print(f"Actual classification: {actual_result}")

    # Create a connection to the server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:

        client_socket.connect((HOST, PORT))

        # Convert the record into JSON and add a newline
        message = json.dumps(traffic_record) + "\n"

        # Send the record
        client_socket.sendall(message.encode("utf-8"))

        # Receive the server's prediction
        response = client_socket.recv(1024).decode("utf-8")

    # Display the prediction
    print("Server prediction:", response)