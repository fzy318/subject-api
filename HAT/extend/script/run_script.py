

def exec_script(script,context):
    """
    执行脚本
    :param script:
    :param context:
    :return:
    """
    if script is None: return
    exec(script,{"context":context})

# exec 第一个参数是字符串python代码，第二个参数是全局变量字典