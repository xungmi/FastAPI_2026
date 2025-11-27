# app.py
from fastapi import FastAPI
import boto3
import os

app = FastAPI()

@app.get("/")
def root():
    return {"msg": "Hello from FastAPI + boto3"}

@app.get("/s3-buckets")
def list_buckets():
    s3 = boto3.client("s3", region_name=os.getenv("AWS_REGION"))
    resp = s3.list_buckets()
    names = [b["Name"] for b in resp.get("Buckets", [])]
    return {"buckets": names}
