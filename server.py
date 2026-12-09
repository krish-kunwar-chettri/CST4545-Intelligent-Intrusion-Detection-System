# Import required libraries
import socket
import pandas as pd
import joblib
import os
import json

# Define the paths to the saved model files
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "decision_tree_model.pkl"
)

PREPROCESSOR_PATH = os.path.join(
    BASE_DIR, "models", "preprocessor.pkl"
)

# Load the trained Decision Tree model
model = joblib.load(MODEL_PATH)

# Load the fitted preprocessing object
preprocessor = joblib.load(PREPROCESSOR_PATH)

print("Decision Tree model loaded successfully.")
print("Preprocessor loaded successfully.")

# Configure server network settings
HOST = "127.0.0.1"
PORT = 5000

print(f"Server will run on {HOST}:{PORT}")

# Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Allow the server to reuse the address
server_socket.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

# Bind the socket to the configured address and port
server_socket.bind((HOST, PORT))

# Listen for incoming client connections
server_socket.listen(1)

print(f"IDS Server is listening on {HOST}:{PORT}")

# Keep the server running to accept multiple clients
while True:

    try:
        # Accept an incoming client connection
        print("\nWaiting for a client connection...")

        client_socket, client_address = server_socket.accept()

        print(f"Client connected from: {client_address}")

        # Receive the complete JSON record, ending at a newline
        received_data = b""

        while not received_data.endswith(b"\n"):
            chunk = client_socket.recv(4096)

            if not chunk:
                break

            received_data += chunk

        if not received_data:
            continue

        # Decode the received data
        traffic_data = received_data.decode("utf-8").strip()

        # Convert JSON into a Python dictionary
        traffic_record = json.loads(traffic_data)

        # Create a DataFrame with the original feature names
        traffic_df = pd.DataFrame(
            [traffic_record],
            columns=preprocessor.feature_names_in_
        )

        # Apply the saved preprocessing object
        processed_traffic = preprocessor.transform(traffic_df)

        # Generate the prediction
        prediction = model.predict(processed_traffic)

        # Convert prediction into readable text
        if prediction[0] == 1:
            result = "ATTACK"
        else:
            result = "NORMAL"

        print("Intrusion Detection Result:", result)

        # Send prediction back to the client
        client_socket.sendall(result.encode("utf-8"))

    except Exception as error:
        print("Error processing client:", error)

    finally:
        # Close the individual client connection
        if 'client_socket' in locals():
            client_socket.close()
            del client_socket
            