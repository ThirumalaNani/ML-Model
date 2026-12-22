CAMPUS PLACEMENT PREDICTION - KAGGLE DATASET

DATA SOURCE
Kaggle: Factors Affecting Campus Placement
https://www.kaggle.com/datasets/benroshan/factors-affecting-campus-placement

DATASET FILE NEEDED
Download Placement_Data_Full_Class.csv from the Kaggle page and copy it into this project folder.
The CSV must be in the same folder as train_model.py and app.py.

RUN THE PROJECT (PowerShell)

1. Install libraries:
   python -m pip install pandas scikit-learn joblib streamlit

2. Train the model:
   python train_model.py

3. Start the UI:
   python -m streamlit run app.py

INPUTS USED
ssc_p      - 10th percentage
hsc_p      - 12th percentage
degree_p   - Degree percentage
workex     - Work experience (No/Yes)
etest_p    - Employability test percentage
mba_p      - MBA percentage

TARGET
status: Placed / Not Placed

NOTE
The salary column is not used as an input because it is blank for students who were not placed.
Model accuracy is printed after training and depends on the train/test split.
