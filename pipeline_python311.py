from google.cloud import storage, bigquery
from google.api_core.exceptions import NotFound

# ---------------- CONFIG ----------------
PROJECT_ID = "gcp-python-data-project"
BUCKET_NAME = "sales_bucket_data_project"
DATASET_ID = "sales_dataset"
TABLE_ID = "sales_data"
LOCAL_CSV = "sales_data.csv"
GCS_FILE_PATH = f"data/{LOCAL_CSV}"
BQ_LOCATION = "asia-south1"

# ---------------- CLIENTS (ADC AUTH) ----------------
# Uses GOOGLE_APPLICATION_CREDENTIALS environment variable
storage_client = storage.Client(project=PROJECT_ID)
bq_client = bigquery.Client(project=PROJECT_ID)

# ---------------- STEP 1: DELETE GCS FILE ----------------
print("🔄 Checking & deleting GCS file...")
try:
    bucket = storage_client.bucket(BUCKET_NAME)
    blob = bucket.blob(GCS_FILE_PATH)
    blob.delete()
    print("✅ Old CSV deleted from GCS")
except NotFound:
    print("⚠️ No existing CSV in GCS (skip)")

# ---------------- STEP 2: DELETE BIGQUERY DATASET ----------------
dataset_ref = f"{PROJECT_ID}.{DATASET_ID}"
print("🔄 Deleting BigQuery dataset (if exists)...")
bq_client.delete_dataset(
    dataset_ref,
    delete_contents=True,
    not_found_ok=True
)
print("✅ Dataset deleted or not found")

# ---------------- STEP 3: UPLOAD CSV TO GCS ----------------
print("⬆️ Uploading CSV to GCS...")
bucket = storage_client.bucket(BUCKET_NAME)
blob = bucket.blob(GCS_FILE_PATH)
blob.upload_from_filename(LOCAL_CSV)
print("✅ CSV uploaded to GCS")

# ---------------- STEP 4: CREATE BIGQUERY DATASET ----------------
print("📦 Creating BigQuery dataset...")
dataset = bigquery.Dataset(dataset_ref)
dataset.location = BQ_LOCATION
bq_client.create_dataset(dataset)
print("✅ Dataset created")

# ---------------- STEP 5: LOAD DATA INTO NEW TABLE ----------------
table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"
job_config = bigquery.LoadJobConfig(
    source_format=bigquery.SourceFormat.CSV,
    skip_leading_rows=1,
    autodetect=True,
    write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
)

uri = f"gs://{BUCKET_NAME}/{GCS_FILE_PATH}"

print("📥 Loading data into BigQuery...")
load_job = bq_client.load_table_from_uri(
    uri,
    table_ref,
    job_config=job_config
)
load_job.result()
print("✅ Data loaded into BigQuery table")

# ---------------- STEP 6: VALIDATION ----------------
print("📊 Validating row count...")
query = f"SELECT COUNT(*) AS row_count FROM `{table_ref}`"
df = bq_client.query(query).to_dataframe()
print(df)

print("🎉 PIPELINE COMPLETED SUCCESSFULLY (Python 3.11)")
