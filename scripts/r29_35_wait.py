"""Wait (up to argv[2] seconds) until the log argv[1] contains 'e_min_pi(t_4)' or a failure marker."""
import sys, time
t0 = time.time()
while time.time() - t0 < float(sys.argv[2]):
    try:
        s = open(sys.argv[1]).read()
    except OSError:
        s = ""
    if "e_min_pi(t_4)" in s or "Traceback" in s or "Killed" in s or "memory" in s.lower():
        break
    time.sleep(20)
print(open(sys.argv[1]).read()[-3000:])
