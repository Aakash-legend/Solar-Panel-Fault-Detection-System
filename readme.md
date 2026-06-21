Use this README content based on what is actually completed.

# Solar Panel Fault Detection System

## Overview

Solar Panel Fault Detection is an AI-powered system designed to automate the identification and classification of faults in photovoltaic (PV) panels using image-based analysis. The system reduces the need for manual inspection by allowing users to upload solar panel images and receive instant fault predictions with confidence scores.

The model detects multiple common solar panel issues such as dust accumulation, bird-drop contamination, snow coverage, electrical damage, and physical damage.

This project demonstrates the practical application of Artificial Intelligence, Computer Vision, and Deep Learning for improving solar panel maintenance and operational efficiency.

## Features

* Solar panel image upload and analysis
* Automatic fault classification using AI
* Real-time prediction with confidence score
* Supports 6 fault categories
* Web-based user interface using Flask
* Fast inference and lightweight deployment

## Fault Categories

* Clean
* Dusty
* Bird-drop
* Electrical-damage
* Physical-Damage
* Snow-Covered

## Tech Stack

Backend:

* Python
* Flask

Machine Learning:

* Ultralytics YOLO
* PyTorch
* OpenCV

Data Processing:

* NumPy
* Pandas

## Model Details

The system uses a YOLOv8 Classification model trained on a curated dataset of solar panel defect images.

Model configuration:

* Model: YOLOv8 Nano Classification
* Epochs: 20
* Image Size: 224x224
* Batch Size: 16
* Device: CPU

Performance:

* Top-1 Accuracy: 90.7%
* Top-5 Accuracy: 99.2%

## Project Workflow

1. Dataset collection and preprocessing
2. Data splitting into train, validation, and test sets
3. Model training using YOLOv8
4. Model validation and evaluation
5. Real-time image prediction
6. Flask integration for deployment

## Project Structure

```text
SolarPDD/
│── app.py
│── train.py
│── predict.py
│── utils.py
│── dataset/
│── dataset_split/
│── runs/
│── static/
│   ├── uploads/
│── templates/
│   ├── index.html
│   ├── result.html
```

## Installation

Clone repository:

```bash
git clone <repository-link>
cd SolarPDD
```

Create conda environment:

```bash
conda create -n solarfault python=3.10
conda activate solarfault
```

Install dependencies:

```bash
pip install ultralytics flask opencv-python numpy pandas
```

## Training

Run:

```bash
python train.py
```

Trained model will be saved in:

```text
runs/classify/train/weights/best.pt
```

## Prediction

Run:

```bash
python predict.py
```

## Running the Web App

Run:

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

## Future Enhancements

* Fault severity estimation
* Power loss prediction
* Maintenance recommendation system
* Historical inspection records
* Dashboard analytics
* PDF report generation
* Fault localization using YOLO detection
* Multi-fault detection in a single image
* Thermal image integration

## Applications

* Solar farm inspection
* Renewable energy maintenance
* Fault monitoring automation
* Smart energy systems
* Predictive maintenance systems

## Conclusion

This system provides an efficient and scalable solution for solar panel fault detection using deep learning. By automating defect analysis, it helps improve maintenance efficiency, reduce downtime, and enhance solar energy reliability.
