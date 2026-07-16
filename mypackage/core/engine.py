from ..io import read,write,init_path
from .utils import validate_data
import os
import csv
def run(input_path,output_path,if_first=False):
    input_path=init_path(input_path)
    output_path=init_path(output_path)
    data=read(input_path)
    if validate_data(data):
        write(data,output_path,if_first)
        print("处理完成")