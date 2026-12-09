# Intelligent Network Intrusion Detection System

## Overview

This project develops an Intelligent Network Intrusion Detection System (IDS) using Machine Learning and Deep Learning techniques. It analyses network traffic records and classifies them as either **NORMAL** or **ATTACK**.

The project covers data exploration, machine learning, neural network development, model evaluation, and a socket-based IDS prototype.

## Project Objectives

- Explore and analyse network traffic data.
- Develop Machine Learning classification models.
- Implement a Neural Network using PyTorch.
- Evaluate and compare model performance.
- Build a socket-based prototype that receives network traffic records and returns intrusion predictions.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- PyTorch
- Matplotlib and Seaborn
- Jupyter Notebook
- TCP Socket Programming

## Project Structure

```text
CST4545-Intelligent-Intrusion-Detection-System/
│
├── datasets/
│   ├── Train.csv
│   └── Test.csv
│
├── models/
│   ├── decision_tree_model.pkl
│   └── preprocessor.pkl
│
├── notebooks/
│   ├── data_exploration.ipynb
│   ├── machine_learning_models.ipynb
│   ├── neural_network.ipynb
│   └── model_comparison.ipynb
│
├── results/
│   ├── part1_visualisations/
│   ├── part2_visualisations/
│   ├── part3_visualisations/
│   └── part4_visualisations/
│
├── client.py
├── server.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Project Components

### Part 1 – Data Exploration and Analysis

Exploration and analysis of the network traffic dataset to understand its structure, distributions, relationships, and attack categories. Visualisations were generated to support the analysis.

### Part 2 – Machine Learning Models

Development and evaluation of two classification models:

- Decision Tree Classifier
- Random Forest Classifier

### Part 3 – Neural Network

Implementation of a feedforward Neural Network using PyTorch. The network uses fully connected layers, ReLU activation, dropout, and binary classification with `BCEWithLogitsLoss`.

### Part 4 – Model Comparison and Evaluation

The models were evaluated using accuracy, precision, recall, and F1-score.

| Model           | Accuracy | Precision | Recall | F1-score |
|:----------------|---------:|----------:|-------:|---------:|
| Decision Tree   | 81.51%   | 95.99%    | 70.47% | 81.27%   |
| Random Forest   | 77.84%   | 96.90%    | 63.09% | 76.42%   |
| Neural Network  | 78.78%   | 92.78%    | 68.02% | 78.49%   |

The Decision Tree achieved the highest accuracy, recall, and F1-score among the three evaluated models. The Random Forest achieved the highest precision.

### Part 5 – Socket-Based IDS Prototype

A basic client-server application was developed using Python TCP sockets.

- `server.py` loads the trained Decision Tree model and preprocessing pipeline.
- `client.py` reads network traffic records from the test dataset and sends them to the server.
- The server processes received records and returns an intrusion prediction.
- The client displays the predicted classification.

The prototype was tested using both normal and attack records, including a five-record demonstration containing three attack records and two normal records. All five predictions matched their expected classifications in that demonstration.

This is a demonstration of the prototype's functionality, not a measure of its overall detection performance.

## Dataset

The `Train.csv` and `Test.csv` files were provided by the module teaching team for this coursework. Their original external source has not been confirmed.

The dataset files are not included in this repository. Place the supplied files inside the `datasets/` directory before running the notebooks or client application.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/krish-kunwar-chettri/CST4545-Intelligent-Intrusion-Detection-System.git
cd CST4545-Intelligent-Intrusion-Detection-System
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

#### Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

#### macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the datasets

Place the module-provided `Train.csv` and `Test.csv` files inside the `datasets/` directory.

## Running the Socket-Based Prototype

Make sure the trained model files are present inside `models/` and the test dataset is available inside `datasets/`.

### Step 1 – Start the server

Open a terminal and run:

```bash
python server.py
```

### Step 2 – Run the client

Open a second terminal, activate the same virtual environment, and run:

```bash
python client.py
```

The client sends test records to the server and displays the predictions returned by the IDS.

## Results and Visualisations

The `results/` directory contains visualisations generated during the project, including:

- Attack category distribution
- Network traffic distribution
- Correlation heatmap
- Decision Tree confusion matrix
- Random Forest confusion matrix
- Neural Network confusion matrix
- Training loss
- Model performance comparison

## Limitations

- The prototype uses a supplied test dataset rather than directly capturing live network traffic.
- The socket-based application demonstrates client-server prediction and is not a complete production IDS.
- Detection performance depends on the training data, preprocessing, and selected model.
- The five-record demonstration is a functional test and should not be interpreted as proof of general detection accuracy.

## Author

Krishna Kunwar

## Academic Module

CST4545 – Programming, Systems and Networks for Modern Computing
