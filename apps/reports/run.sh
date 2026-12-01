#!/bin/bash
set -e
echo "[$(date)] Starting report job"
python /app/report.py
echo "[$(date)] Report job finished"
