
# 全局变量类，用于存取全局变量
class g_Context:
    # 下划线方法，意思是只允许在本类中使用
    _dic = {}

    # 给字典中增加值
    def set_dict(self,key,value):
        self._dic[key] = value

    # 更行字典中的某数据
    def set_by_dict(self,dic):
        self._dic.update(dic)

    # 获取字典中的某个数据
    def get_dict(self,key):
        return self._dic.get(key,None)

    # 获取整个字典的数据
    def show_dict(self):
        return self._dic