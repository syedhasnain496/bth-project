#!/bin/bash
# usage: ./deploy.sh v1   (deploy ya rollback, dono isi se)
p=5001
for n in expense-tracker loan-calculator budget-planner invoice-generator; do
  docker rm -f $n 2>/dev/null
  docker run -d --name $n -p $p:5000 localhost:5000/$n:$1
  p=$((p+1))
done
