#!/bin/bash

if [ $# -lt 1 ]; then
    echo "Usage: assign2.bash filename1 [filename2 ...]"
    exit 1
fi

today=$(date +%m/%d/%Y)
sed -i -E -e "s|<date>|$today|g" -f assign2.sed "$@"
