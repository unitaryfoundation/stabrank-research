#!/bin/bash
# Wind-down: stop the enumerations that are not needed for the final report
# (n=10 product enumerations: both ranks are already proved at 18; n=10 slack 2).
pkill -f 'eo_enum.py --case 10 --set products' && echo "killed n=10 products enumerations"
pkill -f 'eo_enum.py --case 10 --set dict --target E --slack 2' && echo "killed n=10 slack-2"
sleep 2
echo "load $(cut -d' ' -f1-3 /proc/loadavg); solvers $(pgrep -c -f 'python.*(eo_enum|joint|rank_ilp).py')"
exit 0
