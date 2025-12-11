import subprocess, sys
p = subprocess.run([sys.executable, "assistant_test.py"], capture_output=True, text=True)
output = p.stdout.strip()
if output == "ASSISTANT_OK_v1":
    print("PASS")
    sys.exit(0)
else:
    print("FAIL: got:", repr(output))
    sys.exit(2)
