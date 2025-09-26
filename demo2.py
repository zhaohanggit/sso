
import xmltodict
result=r"""<?xml version="1.0" encoding="UTF-8"?>
<output>
  <message>
    <result>1</result>
    <description>正常</description>
  </message>
  <data>
    <list>
      <id>用户ID</id>
      <name>用户姓名</name>
      <orgid>组织ID</orgid>
      <orgname>组织名称</orgname>
      <sex>性别</sex>
      <birthdate>出生日期</birthdate>
      <email>邮箱</email>
      <userisactive>用户状态（1：活动，0：非活动）</userisactive>
      <empduty>职务</empduty>
      <useraccounts>用户账号1</useraccounts>
      <empidcard>身份证号</empidcard>
    </list>
    <list>
      <id>用户ID</id>
      <name>用户姓名</name>
      <orgid>组织ID</orgid>
      <orgname>组织名称</orgname>
      <sex>性别</sex>
      <birthdate>出生日期</birthdate>
      <email>邮箱</email>
      <userisactive>用户状态（1：活动，0：非活动）</userisactive>
      <empduty>职务</empduty>
      <useraccounts>用户账号2</useraccounts>
      <empidcard>身份证号</empidcard>
    </list>
  </data>
</output>"""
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
print(ret)
