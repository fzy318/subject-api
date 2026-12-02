import os.path

import yaml

from HAT.core.globalContext import g_Context


# 读取yaml文件中的数据
def read_yaml_case(file_path):
    """
    拿到yaml文件，读取里面的数据
    :param file_path: yaml文件路径
    :return:
    """
    caseInfos = []
    with open(file_path, 'r',encoding="utf-8") as file:
        yaml_data = yaml.load(file, Loader=yaml.FullLoader)
    caseInfos.append(yaml_data)
    return caseInfos


# 将context.py的文件中数据读出来，保存在全局变量中
def load_context_from_yaml(folder_path):
    try:
        # 拼接context文件的路径
        yaml_files = os.path.join(folder_path, 'context.yaml')
        # 读取context.py文件中的数据
        with open(yaml_files, 'r',encoding="utf-8") as file:
            data = yaml.load(file, Loader=yaml.FullLoader)
            # 若数据存在，把数据存在全局变量中
            if data:
                g_Context().set_by_dict(data)   # 把更新全局变量中的数据
            else:
                print("context.yaml中无数据")
    except Exception as e:
        print(f"{folder_path}目录下的context.py文件不存在",e)
        return False



if __name__ == '__main__':
    # yaml_data = read_yaml_case(r"../../examples/api_yaml_data/apiYamlCase.yaml")
    yaml_data = read_yaml_case(r"../../examples/api_yaml_data/1_login.yaml")
    print(yaml_data)