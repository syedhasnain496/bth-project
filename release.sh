#!/bin/bash
# usage: ./release.sh v1
for n in expense-tracker loan-calculator budget-planner invoice-generator; do
  docker build -t localhost:5000/$n:$1 apps/$n
  docker push localhost:5000/$n:$1
done
