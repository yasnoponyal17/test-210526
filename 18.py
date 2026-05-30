# Основа кода взята из лабораторной работы, посвященной S3
# https://github.com/yasnoponyal17/yandex-cloud-storage
import boto3
import os
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client(
	's3',
	endpoint_url='https://storage.yandexcloud.net',
	aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
  aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
	)

def upload_file(bucket, key, filename):
    s3.upload_file(Filename=filename, Bucket=bucket, Key=key)
    print(f"Файл {key} успешно загружен.")

if __name__ == "__main__":
    upload_file('compworkshop', 'image.png', 'image.png')