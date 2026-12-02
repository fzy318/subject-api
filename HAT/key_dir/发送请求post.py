
class 发送请求post:

    def __init__(self,request):
        self.request = request

    def 发送请求post(self,**kwargs):
        base_url = kwargs.get('请求地址', None)
        # params = kwargs.get("",None)
        # URL参数中的 s 是接口路径，需要拼到请求地址后面
        path = (kwargs.get("URL参数") or {}).get("s", "")
        url = base_url.rstrip("/") + "/" + path.lstrip("/")
        data = kwargs.get("请求数据", None)
        headers = kwargs.get("请求头", None)
        files = kwargs.get("files", [])
        data_type = kwargs.get("数据类型", "json").lower()

        # 整合请求参数
        request_data = {
            "url": url,
            "files": files,
            "headers": headers
        }
        # data_type["json"]  {"json":"data"}
        if data_type == "json":
            request_data["json"] = data
        elif data_type == "data":
            request_data["data"] = data
        else:
            raise ValueError("无请求数据类型")
        response = self.request.request("post", **request_data)
        print("响应内容",response.text)
        return response