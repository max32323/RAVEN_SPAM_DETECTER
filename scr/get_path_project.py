import os

def get_path(count=1):
    PATH = '\\'.join(os.getcwd().replace('tests\\', '').split('\\')[:-count])
    return PATH


