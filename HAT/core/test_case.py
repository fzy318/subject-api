import copy

import pytest

import os
import sys

from tqdm import tqdm

from HAT.core.globalContext import g_Context
from HAT.extend.script.run_script import exec_script
from HAT.utils.varRender import refresh

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from HAT.parse import yamlCaseParse
from HAT.keywords.api_keywords import Keywords
import requests




class TestCase:
    # 把context.py文件中的数据更新到全局变量中，调用
    yamlCaseParse.load_context_from_yaml(r"./examples/api_yaml_data")
    # 读取用例文件
    data = yamlCaseParse.read_yaml_case(r"/Users/mac/atm/subject-api/examples/api_yaml_data/1_login.yaml")

    @pytest.mark.parametrize("caseInfo", data)
    def test_case(self,caseInfo):
        # 实例化请求对象
        keywords = Keywords(requests)
        # 获取用例基础配置
        base_info = caseInfo.get("基础配置",{})

        # 从用例中拿ddt数据，现在没有ddt数据，就没用到
        local_context = caseInfo.get("local_context",{})

        # 从全局变量中复制一份数据（3）
        context = copy.deepcopy(g_Context().show_dict())
        context.update(local_context) # 更新local_context的值

        # 获取前置脚本的数据，全局变量context中拿到值渲染给前置脚本（3）
        pre_script = refresh(caseInfo.get("前置脚本",None),context)  # 这里拿到的是字符串
        if pre_script:
            for script in eval(pre_script):
                exec_script(script,context)

        # 获取用例标题
        step_name = base_info.get("用例标题",None)
        # 获取用例步骤
        steps = caseInfo.get("用例步骤",None)

        # 加进度条-key—dir之后，安装：pip install tqdm
        with tqdm(total=len(steps),desc="开始执行") as pbar:
            # 发送请求：地址，请求参数，请求数据，请求方式
            for step in steps:
                step_key = list(step.keys())[0]  # 拿到字典的键
                step_value = list(step.values())[0]  # 拿到字典的值
                print("字典的键为：",step_key)
                print("字典的值为：",step_value)

                # 加进度条：
                pbar.set_description(f"{base_info}-当前步骤：{step_name}")
                pbar.update(1)   # 每次更行一格

                # 增加渲染内容替换
                # 从全局变量中复制一份内容
                # context = copy.deepcopy(g_Context().show_dict())

                # 全局变量的值替换给用例步骤,转换为python类型
                step_value = eval(refresh(step_value,context))

                # 获取操作类型
                key = step_value["操作类型"]   # 发送请求post
                try:
                    # 从keywords中去寻找key方法
                    key_func = keywords.__getattribute__(key)
                except AttributeError as e:
                    # print("keywords中没有改操作类型",e)

                    # 从context.py中获取key_dir的路径数据,因为前面已经从此文件中拿到了全部数据且放在了全局变量中
                    if g_Context().get_dict("key_dir") is not None:
                        # 扩展的方法 key_dir
                        sys.path.append(g_Context().get_dict("key_dir"))
                        # 导入模块
                        module = __import__(key)
                        # 获取模块中的方法
                        class_ = getattr(module, key)
                        # 实例化类调用方法
                        key_func = class_(requests).__getattribute__(key)
                key_func(**step_value)

        # 获取后置脚本数据
        post_script = refresh(caseInfo.get("后置脚本",None),context)
        if post_script:
            for script in eval(post_script):
                exec_script(script,context)


# 先封装keywords
# 在读取yaml文件，把数据放在列表中
# 在用pytest读取yaml文件数据（必须是列表）
# 核心用例中对数据进行处理
# 处理后，调用keywords方法，执行用例
# 若keywords方法中没有该方法，添加扩展方法，调用扩展方法key-dir，执行用例
# 添加日志进度条


if __name__ == '__main__':
    pytest.main(["-vs","/Users/mac/atm/subject-api/HAT/core/test_case.py"])