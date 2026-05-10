import os
import time

pid = os.fork()

if pid == 0:
    print(f"child: PID={os.getpid()} running...")
    time.sleep(2)
    print("child: finish work.")
else:
    print(f"parent: wairing for child(PID={pid})...")
    os.wait()
    print("parent: child completed. parent exiting.")