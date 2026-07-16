import csv
from .init_path import *

def write(data,filepath,if_first=False):
    csv_path=init_path(filepath)
    if if_first:
        mode='w'
    else:
        mode='a'
    try:
        with open(csv_path,mode,newline='', encoding='utf-8-sig') as f:
            writer =csv.writer(f)
            for i in data:
                if not if_first:
                    if_first=True
                    continue
                writer.writerow(i)
            print(f'正在写入到{filepath}')
    except Exception as e:
        print(f"读取文件失败:{e}")
if __name__=='__main__':
    write([[1005, "Liu", 99],[1006,'li',123]],"student.csv")