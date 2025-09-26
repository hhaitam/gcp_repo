from google.cloud import storage

BUCKET_NAME = "<labnine>"

def ingest():
    client = storage.Client()
    bucket = client.bucket(BUCKET_NAME)
    blob = bucket.blob("raw/covid.csv")
    blob.upload_from_filename("tasks/covid.csv")
    print("Ingestion to GCS complete")
