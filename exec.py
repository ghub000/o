import os

pid = os.fork()

if pid == 0:
    print("child now ececuting another program using exec()...")
    os.execlp("ls", "ls")
else:
    os.wait()
    print("Parent:child executed new program and finished.")