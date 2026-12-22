"""Run from any folder with Python 3.12 after installing requirements."""
import os,sys,subprocess
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
os.environ['OPENBLAS_NUM_THREADS']='1'
for script,log in [('analyze.py','audit.txt'),('validate.py','validation.txt')]:
    print('Running',script,flush=True)
    result=subprocess.run([sys.executable,script],stdout=subprocess.PIPE,text=True,check=True)
    Path(log).write_text(result.stdout,encoding='utf8')
    print(result.stdout)
