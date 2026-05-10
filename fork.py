import os

print("Befor fork: I am the main process")
pid = os.fork()

if pid == 0:
    print(f"I an the child process, my PID:{os.getpid()}, my parent PID {os.getppid()}")
else:
    print(f"I am the parent process, my PID:{os.getpid()}, my child PID {pid}")