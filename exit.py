import os
import sys

pid = os.fork()

if pid == 0:
    print("child process: performing some task...")
    sys.exit(0)
else:
    os.wait()
    print("parent process: child exited successfully.")