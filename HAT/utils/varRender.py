

from jinja2 import Template


def refresh(target,context):
    """
    原理：字符串模版和字典来进行替换操作
    :param target: 目标字符串，需要有个字符串的模版 {"name":"{{变量名}}"}
    :param context: 源字典。{"name":"张三","age":18,"sex":"男"}
    :return:
    """

    return Template(str(target)).render(context)


if __name__ == '__main__':
    # target = {"name":"{{name}}"}   # {'name': '张三'}
    # target = {"name": "{{sex}}"}   # {'name': '男'}
    target = {"name": "{{sex}}","age":17}    # {'name': '男', 'age': 17}
    context = {"name":"张三","age":18,"sex":"男"}
    res = refresh(target,context)
    print(res)
