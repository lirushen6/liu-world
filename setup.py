from setuptools import setup, find_packages


# 读取 requirements.txt (如果有的话)
def parse_requirements(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line and not line.startswith('#')]
    except FileNotFoundError:
        return []


setup(
    name='DataProcessor',
    version='0.1.0',
    description='合并相同列名的csv文件',
    author='Liu Run',
    author_email='3342114911@qq.com',
    packages=find_packages(),
    install_requires=parse_requirements('requirements.txt'),
    python_requires='>=3.6',
)