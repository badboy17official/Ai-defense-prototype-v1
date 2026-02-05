"""
Dataset utilities for downloading and preprocessing UNSW-NB15 for threat detection.
"""
import os
import pandas as pd
import urllib.request
import zipfile

DATA_URL = "https://cloudstor.aarnet.edu.au/plus/s/2DhnLGqJgHfQh9V/download"
DATA_DIR = "data/unsw_nb15"
CSV_FILE = "UNSW-NB15_1.csv"

FEATURES = ['ct_dst_sport_ltm', 'ct_src_dport_ltm', 'ct_dst_src_ltm', 'ct_src_ltm', 'ct_srv_dst', 'ct_srv_src',
            'ct_dst_ltm', 'ct_src_dport_ltm', 'ct_dst_src_ltm', 'ct_src_ltm', 'ct_srv_dst', 'ct_srv_src',
            'ct_dst_ltm', 'ct_src_dport_ltm', 'ct_dst_src_ltm', 'ct_src_ltm', 'ct_srv_dst', 'ct_srv_src',
            'ct_dst_ltm', 'ct_src_dport_ltm', 'ct_dst_src_ltm', 'ct_src_ltm', 'ct_srv_dst', 'ct_srv_src',
            'ct_dst_ltm', 'ct_src_dport_ltm', 'ct_dst_src_ltm', 'ct_src_ltm', 'ct_srv_dst', 'ct_srv_src',
            'ct_dst_ltm', 'ct_src_dport_ltm', 'ct_dst_src_ltm', 'ct_src_ltm', 'ct_srv_dst', 'ct_srv_src']

LABEL_COL = 'label'


def download_unsw_nb15():
    os.makedirs(DATA_DIR, exist_ok=True)
    zip_path = os.path.join(DATA_DIR, 'UNSW-NB15.zip')
    if not os.path.exists(zip_path):
        print("Downloading UNSW-NB15 dataset...")
        urllib.request.urlretrieve(DATA_URL, zip_path)
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(DATA_DIR)
    print("Extracted UNSW-NB15 dataset.")


def load_unsw_nb15():
    csv_path = os.path.join(DATA_DIR, CSV_FILE)
    if not os.path.exists(csv_path):
        download_unsw_nb15()
    df = pd.read_csv(csv_path)
    # Select numeric features and label
    features = [col for col in df.columns if df[col].dtype in ['int64', 'float64']]
    X = df[features].fillna(0).values
    y = df[LABEL_COL].values if LABEL_COL in df.columns else None
    return X, y
