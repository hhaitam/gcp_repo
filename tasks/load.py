from google.cloud import bigquery

BUCKET_NAME = "<labnine>"
BQ_DATASET = "labnine"
BQ_TABLE = "covid_clean"

def load():
    client = bigquery.Client()
    table_id = f"{client.project}.{BQ_DATASET}.{BQ_TABLE}"
    
    job = client.load_table_from_uri(
        f"gs://{BUCKET_NAME}/raw/covid_clean.csv",
        table_id,
        job_config=bigquery.LoadJobConfig(
            source_format=bigquery.SourceFormat.CSV,
            skip_leading_rows=1,
            autodetect=True
        )
    )
    job.result()
    print("Load to BigQuery complete")
