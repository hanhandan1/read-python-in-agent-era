import subprocess, sys
script = "import sys; print('ready'); sys.exit(0)"
job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)
print(job.stdout.strip(), job.returncode == 0)
