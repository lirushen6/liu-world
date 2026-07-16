import csv
from .init_path import *

def read(filepath):
    """
    显示读取进行，返回数据为字典类型
    :param filepath: 文件名
    :return: 文件的数据
    """
    csv_path=init_path(filepath)
    try:
        with open(csv_path, mode='r', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            print(f'正在读取文件{filepath}')
            a=[]
            for row in reader:
                a.append(row)
        return a
    except Exception as e:
        print(f"读取文件失败,错误原因：{e}")
if __name__ == '__main__':
    print(read("student.csv"))
