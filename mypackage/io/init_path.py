import os
def init_path(path):
    current_file=os.path.abspath(__file__)
    current_dir=os.path.dirname(current_file)
    package_dir=os.path.dirname(current_dir)
    project_root=os.path.dirname(package_dir)
    csv_path=os.path.join(project_root,path)
    return csv_path