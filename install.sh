#!/bin/bash
set -e

python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install numpy pandas scikit-learn matplotlib streamlit joblib
python data_gen.py
python train.py
streamlit run app.py