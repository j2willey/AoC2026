#!/bin/bash 
sort input.txt | uniq -c | sort -nr | tail -3 | awk '{print $2}' | awk ' BEGIN {product=1} {product*=$1} END {print product}'
