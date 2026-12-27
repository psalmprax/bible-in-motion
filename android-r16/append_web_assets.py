"""Append the complete frozen Android web asset tree to a native unsigned APK."""
import sys,zipfile,shutil
from pathlib import Path
base,destination,web=map(Path,sys.argv[1:4])
shutil.copyfile(base,destination)
stored={".mp4",".webm",".webp",".png",".jpg",".jpeg",".ogg",".mp3",".woff2",".zip"}
files=sorted(web.rglob("*"))
count=0
with zipfile.ZipFile(destination,"a",allowZip64=False) as z:
    assert not any(n.startswith("assets/web/") for n in z.namelist())
    for p in files:
        if p.is_symlink():raise RuntimeError("Frozen source may not contain symbolic links: "+str(p))
        if not p.is_file():continue
        rel=p.relative_to(web).as_posix()
        if rel.startswith("/") or ".." in p.relative_to(web).parts:raise RuntimeError("Invalid asset path")
        method=zipfile.ZIP_STORED if p.suffix.lower() in stored else zipfile.ZIP_DEFLATED
        z.write(p,"assets/web/"+rel,compress_type=method,compresslevel=5 if method==zipfile.ZIP_DEFLATED else None)
        count+=1
print(f"Packaged {count} web assets; compressed text, stored image/video")
