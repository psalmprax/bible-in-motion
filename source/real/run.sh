#!/bin/bash
exec env -i PATH=$PATH HOME=/root OMP_NUM_THREADS=2 python3 "$@"
