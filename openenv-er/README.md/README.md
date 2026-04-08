# ER Resource Management OpenEnv

## Description
This environment simulates hospital emergency room resource allocation.

## Observation Space
- waiting_patients
- critical_patients
- available_doctors
- available_beds
- time_step

## Action Space
- treat_patients
- assign_doctors
- allocate_beds

## Tasks
- easy
- medium
- hard

## Run
pip install -r requirements.txt
python app.py

## Inference
python inference.py