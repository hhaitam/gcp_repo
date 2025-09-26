from prefect import flow, task
import requests
import pandas as pd
from google.cloud import storage, bigquery
from google.cloud import storage
import os

# --- CONFIG GCP ---
BUCKET_NAME = "labnine"
DATASET_NAME = "labnine"
RAW_FILE_PATH = "raw/covid.csv"
CLEAN_FILE_PATH = "raw/covid_clean.csv"
TEMP_PATH = r"C:\Users\ncjkfez\Desktop\labnine\tmp"
# --- TASKS ---
@task
def extract():
    url = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/latest/owid-covid-latest.csv"
    r = requests.get(url)
    local_file = f"{TEMP_PATH}\\covid.csv"
    with open(local_file, "wb") as f:
        f.write(r.content)
    return local_file

@task
def ingest(local_file):
    key_path = r"C:\Users\ncjkfez\Desktop\labnine\gcp_credentials.json"
    client = storage.Client.from_service_account_json(key_path)
    bucket_name = "labnine"
    bucket = client.get_bucket(bucket_name)
    blob = bucket.blob("raw/covid.csv")
    blob.upload_from_filename(local_file)
    return f"gs://{bucket_name}/raw/covid.csv"

@task
def transform():
    local_file = f"{TEMP_PATH}\\covid.csv"
    df = pd.read_csv(local_file)
    df2 = df[["location", "new_cases"]]
    clean_file = f"{TEMP_PATH}\\covid_clean.csv"
    df2.to_csv(clean_file, index=False)
    return clean_file

@task
def load(clean_path):
    client = storage.Client()
    blob = client.bucket(BUCKET_NAME).blob(CLEAN_FILE_PATH)
    blob.upload_from_filename(clean_path)

    bq_client = bigquery.Client()
    table_id = f"{bq_client.project}.{DATASET_NAME}.covid_clean"
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        autodetect=True,
        skip_leading_rows=1
    )

    uri = f"gs://{BUCKET_NAME}/{CLEAN_FILE_PATH}"
    load_job = bq_client.load_table_from_uri(uri, table_id, job_config=job_config)
    load_job.result()  # attend la fin
    return f"{table_id} loaded successfully!"

# --- FLOW ---
@flow
def covid_pipeline():
    local_csv = extract()
    ingest(local_csv)
    clean_csv = transform()
    load(clean_csv)

if __name__ == "__main__":
    covid_pipeline()
