import os,re
e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input')
o=e('MAKEFUN_OUTPUT_DIR','/output')
n,=os.listdir(i)
os.makedirs(o,exist_ok=1)
print(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(i+'/'+n,'rb').read()))),file=open(o+'/'+n[:-3]+'.out','w'))
