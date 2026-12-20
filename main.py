import os,re
e=os.getenv;os.chdir(e('MAKEFUN_INPUT_DIR'));f,=os.listdir()
open(e('MAKEFUN_OUTPUT_DIR')+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))))