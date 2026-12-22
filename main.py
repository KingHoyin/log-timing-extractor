import os,re
for f in os.listdir("/input"):
 if f[-3:]==".in":
  os.makedirs("/output",exist_ok=1)
  open("/output/"+f[:-3]+".out","w").write(str(sum(map(int,re.findall(rb"took=(\d{1,30})ms",open("/input/"+f,"rb").read())))))
