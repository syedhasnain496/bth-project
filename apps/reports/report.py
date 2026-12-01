import os
import sys
from datetime import datetime

VERSION = os.getenv("APP_VERSION", "1.0.0")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "/reports")
S3_BUCKET = os.getenv("S3_BUCKET")

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    now = datetime.now()
    filename = f"report-{now.strftime('%Y%m%d-%H%M%S')}.txt"
    path = os.path.join(OUTPUT_DIR, filename)

    with open(path, "w") as f:
        f.write("DESC Nightly Report\n")
        f.write(f"Generated at: {now.isoformat()}\n")
        f.write(f"Job version: {VERSION}\n")
        f.write("Total students: 120 (sample data)\n")
        f.write("Total courses: 8 (sample data)\n")

    print(f"Report written: {path}")

    if S3_BUCKET:
        import boto3
        boto3.client("s3").upload_file(path, S3_BUCKET, f"reports/{filename}")
        print(f"Uploaded to s3://{S3_BUCKET}/reports/{filename}")

    return 0

if __name__ == "__main__":
    sys.exit(main())
