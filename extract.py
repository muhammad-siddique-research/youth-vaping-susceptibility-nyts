import pandas as pd,zipfile,io,pathlib,hashlib,urllib.request
def fetch(y):
    path=pathlib.Path(f'data/{y}.zip')
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        num={2024:191304,2025:191376}[y]
        urllib.request.urlretrieve(f'https://www.fda.gov/media/{num}/download?attachment',path)
    raw=path.read_bytes()
    print(y,hashlib.sha256(raw).hexdigest(),flush=True)
    z=zipfile.ZipFile(io.BytesIO(raw))
    f=io.BytesIO(z.read(next(t for t in z.namelist() if t.endswith('.sas7bdat'))))
    fields=['Q2','Q3']+['Q'+str(j) for j in ([6,30,31,32,33] if y==2024 else [5,28,29,30,31])]
    chunks=[]
    for x in pd.read_sas(f,format='sas7bdat',chunksize=1500):
        x.columns=x.columns.str.upper()
        chunks.append(x[fields+[k for k in x if k.startswith(('PSU','STRAT','WT_','WEIGHT','FINALW'))]])
    return pd.concat(chunks)
