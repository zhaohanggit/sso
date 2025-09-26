# encoding: utf-8
from flask import Flask, request, jsonify, make_response

app = Flask(__name__)
from suds.client import Client
import xmltodict
import codecs
from rsautils import decode_rsa
import logging
from logging.handlers import TimedRotatingFileHandler
import os
import requests

# 确保日志目录存在
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

# 创建一个日志记录器
logger = logging.getLogger('my_logger')
logger.setLevel(logging.DEBUG)

# 创建一个按天轮转的日志处理器
log_file = os.path.join(log_dir, "model.log")  # 日志文件路径
handler = TimedRotatingFileHandler(
    log_file,  # 日志文件路径
    when='midnight',  # 每天午夜轮转
    interval=1,  # 轮转间隔（天）
    backupCount=7,  # 保留的旧日志文件数量
    encoding='utf-8'  # 文件编码
)
handler.setLevel(logging.DEBUG)
handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))

# 添加后缀，例如：app.log.2023-10-05
handler.suffix = "%Y-%m-%d"

# 避免日志文件名冲突，例如：app.log.2023-10-05.log
handler.extMatch = r"^\d{4}-\d{2}-\d{2}$"

# 将处理器添加到日志记录器
logger.addHandler(handler)

# 将Flask的默认日志记录器的处理器替换为自定义处理器
app.logger.handlers = []
app.logger.addHandler(handler)
app.logger.setLevel(logging.DEBUG)


url=r'http://21.71.66.10:7001/defaultroot/xfservices/GeneralWeb?wsdl'
key=r'73D08BF08604E2B805166C45D323522E'

private_key_pem = """-----BEGIN PUBLIC KEY-----
MIIBVQIBADANBgkqhkiG9w0BAQEFAASCAT8wggE7AgEAAkEArezjEHqWbW68zWBK9VOImhq/TajhW+xOO4eb+J0CP56t4148YA9w/MXk7kBHI4fNpFL8BR5eBeZzDSjSePbnpQIDAQABAkEAqpr5yMpXEJVVgif4n1kHYBLooKcOGHtd6isFpgNtlzTOLdO4ovzPzk5V7wY6l32PdQjtLeqNF/0SjPBMzYKVaQIhAPkrZxOkRVP7kNhTu2LtN+RQZ28dVHswe3/X59UowGQrAiEAsrFxaTPfADNyNwZK98QR78TGNmBxSTS+PVtL5NDI628CIHN5LdfodUiqeUIH6/u4vAJPUOAp05ETsuhYgtRCgobpAiBeBigapwSL4oYSlekUfcLCWtPBAPYbAvmm50cD2ygdWQIhAPVo1ipg9kTL5Yqk0vUlnadjjMr/a/lDJ8fKTjarWVf7
-----END PUBLIC KEY----"""
@app.route('/getUserList', methods=['POST'])                 
def getUserList():


    inputs = "<input><key>"+key+"</key><cmd>getUserList</cmd><domain>0</domain></input>"
    app.logger.info("调用获取用户列表接口入参：")
    app.logger.info(inputs)
    print(inputs)
    
    client=Client(url)    
    
    print (client)
    print ('------------------------------')
    result= client.service.OAManager(inputs)
    app.logger.info("调用获取用户列表接口出参：")
    app.logger.info(result)
    print (result)
#   result=r"""<?xml version="1.0" encoding="UTF-8"?>
# <output>
#   <message>
#     <result>1</result>
#     <description>正常</description>
#   </message>
#   <data>
#     <list>
#       <id>用户ID</id>
#       <name>用户姓名</name>
#       <orgid>组织ID</orgid>
#       <orgname>组织名称</orgname>
#       <sex>性别</sex>
#       <birthdate>出生日期</birthdate>
#       <email>邮箱</email>
#       <userisactive>用户状态（1：活动，0：非活动）</userisactive>
#       <empduty>职务</empduty>
#       <useraccounts>用户账号1</useraccounts>
#       <empidcard>身份证号</empidcard>
#     </list>
#     <list>
#       <id>用户ID</id>
#       <name>用户姓名</name>
#       <orgid>组织ID</orgid>
#       <orgname>组织名称</orgname>
#       <sex>性别</sex>
#       <birthdate>出生日期</birthdate>
#       <email>邮箱</email>
#       <userisactive>用户状态（1：活动，0：非活动）</userisactive>
#       <empduty>职务</empduty>
#       <useraccounts>用户账号2</useraccounts>
#       <empidcard>身份证号</empidcard>
#     </list>
#   </data>
# </output>"""
    # 1. XML -> dict
    data = xmltodict.parse(result)

    # 2. 取出 list 节点（可能是 dict 或 list）
    user_list = data['output']['data']['list']
    if not isinstance(user_list, list):          # 只有一条记录时 xmltodict 会退化成 dict
        user_list = [user_list]

    # 3. 提取指定字段
    ret = []
    for u in user_list:
        ret.append({
            'id': u.get('id'),
            'name': u.get('name'),
            'useraccounts':u.get('useraccounts'),  # 兼容大小写/复数
            'orgname': u.get('orgname')
        })
    app.logger.info("解析后的ret数据：")
    app.logger.info(ret)
    headers = {
        "Content-Type": "application/json" # 如果需要发送 JSON 数据
    }

    # 发送 POST 请求


    response = requests.post(synDataUrl, json=jsonify(ret),headers=headers)
    # 4. 返回 JSON 数组
    return jsonify(ret)


import json
@app.route('/getUserInfo', methods=['GET'])                 
def getUserInfo():
    accounts = request.args.get('accounts') 
    accounts=decode_rsa(accounts,private_key_pem)
    app.logger.info("RSA解密后的accounts是")
    app.logger.info(accounts)
    #ccounts="test1"#测试数据
    inputs = f"<input><key>"+key+"</key><cmd>getUserInfoByUserAccounts</cmd><accounts>{accounts}</accounts></input>"
    app.logger.info ("调用获取单个用户信息接口入参：")
    app.logger.info(inputs)
    client=Client(url)    
    
    app.logger.info (client)
    result= client.service.OAManager(inputs)
    app.logger.info ('-------------获取单个用户信息返回结果如下：-----------------')
    app.logger.info ("调用获取单个用户信息接口出参：")
    app.logger.info (result)
#     result=r"""<?xml version="1.0" encoding="UTF-8"?>
# <output>
#   <message>
#     <result>1</result>
#     <description>正常</description>
#   </message>
#   <data>

#       <id>用户ID</id>
#       <name>用户姓名</name>
#       <orgid>组织ID</orgid>
#       <orgname>组织名称</orgname>
#       <sex>性别：0-男，1-女</sex>
#       <email>邮箱</email>
#       <duty>职务</duty>
#       <empMobilePhone>电话号码1</empMobilePhone>
#       <empMobilePhone2>手机号码2</empMobilePhone2>
#       <empbusinessPhone>办公电话</empbusinessPhone>
#       <empLivingPhoto>用户头像/base64串</empLivingPhoto>
# 	<domainid>域Id</domainid>
#   </data>
# </output>"""
    # 1. XML -> dict
    data = xmltodict.parse(result)

    # 2. 取出 data 节点（单用户）
    user = data['output']['data']
    app.logger.info ("解析后的数据user：")
    app.logger.info (user)
    # 3. 直接返回 JSON 字符串（ensure_ascii=False 保留中文）
    return json.dumps(user, ensure_ascii=False)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001,debug=True)  # 绑定到所有接口