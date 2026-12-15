#!/bin/bash
awk -f "$(dirname "$0")/assign3.awk" "$@"
