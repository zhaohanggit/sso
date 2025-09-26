from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5   # 与 Java 默认 "RSA/ECB/PKCS1Padding" 对应
import base64

def encode_rsa(plain_text: str, public_key_pem: str) -> str:
    """
    RSA 公钥加密 -> Base64 字符串
    :param plain_text: 待加密明文
    :param public_key_pem: PKCS#8 格式公钥字符串（含 -----BEGIN PUBLIC KEY-----）
    :return: Base64 编码的密文
    """
    public_key = RSA.import_key(public_key_pem)
    cipher = PKCS1_v1_5.new(public_key)
    encrypted = cipher.encrypt(plain_text.encode('utf-8'))
    encrypted_b64 = base64.b64encode(encrypted).decode('utf-8')
    print("加密后数据：", encrypted_b64)
    return encrypted_b64


def decode_rsa(encrypted_b64: str, private_key_pem: str) -> str:
    """
    RSA 私钥解密
    :param encrypted_b64: Base64 编码的密文
    :param private_key_pem: PKCS#8 格式私钥字符串（含 -----BEGIN PRIVATE KEY-----）
    :return: 解密后的明文
    """
    private_key = RSA.import_key(private_key_pem)
    cipher = PKCS1_v1_5.new(private_key)
    encrypted = base64.b64decode(encrypted_b64)
    decrypted = cipher.decrypt(encrypted, None)   # 第二个参数为 sentinel，可忽略
    plain_text = decrypted.decode('utf-8')
    print("解密后数据：", plain_text)
    return plain_text


# ----------------- demo -----------------
if __name__ == '__main__':
    # 示例密钥（仅演示，实际用你自己的）
    pub = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAqfGOa/VgyGAIQ2KKJBIp
g3wwoYAfgp7rrjzlWP/8LEnb5nGi3ASK7T5VgOvEaWnxTjWmt853VTLmg5SnlqXj
RfdYUTKuERrDPQEXUY+RL3OiDg2FZF+pQWMMhmRHexw5hkOOXi/XjFlDaDLSauLQ
3uC+nJSlZ3QC/eYpI+xlJkiXaGLFL6qtLcHIb6xAjOnDvxtery+rhvvITUQQ7G79
BI5R9bbNdDbJaYoi1tlecdeVKrPmXZQ1BXI24+UpzQxF/GNgDg2c57atJjxu28ja
VgibD6C2Hhc/hNUEgmZEvDypxTtBc9WjTc0HjtTdeHzy1LHRFFtu/0sVVxB40bZD
iwIDAQAB
-----END PUBLIC KEY-----"""

    pri = """-----BEGIN RSA PRIVATE KEY-----
MIIEogIBAAKCAQEAqfGOa/VgyGAIQ2KKJBIpg3wwoYAfgp7rrjzlWP/8LEnb5nGi
3ASK7T5VgOvEaWnxTjWmt853VTLmg5SnlqXjRfdYUTKuERrDPQEXUY+RL3OiDg2F
ZF+pQWMMhmRHexw5hkOOXi/XjFlDaDLSauLQ3uC+nJSlZ3QC/eYpI+xlJkiXaGLF
L6qtLcHIb6xAjOnDvxtery+rhvvITUQQ7G79BI5R9bbNdDbJaYoi1tlecdeVKrPm
XZQ1BXI24+UpzQxF/GNgDg2c57atJjxu28jaVgibD6C2Hhc/hNUEgmZEvDypxTtB
c9WjTc0HjtTdeHzy1LHRFFtu/0sVVxB40bZDiwIDAQABAoIBAE8cL5x6Aa/FZJNZ
z8yy17hpm4nSxthbeoMFvg4MPCuxxjgkNhgN1U5TciItnqUjuD0cJJvz9QEoTL57
+PfcCUyMtAQ4f2de+fvwAhbpqkBYp9u615m+HmBd53q4O75HiU/DKwcVZlXjR8m9
vs4a//iAzrq9R7I9AxeGiSg752pGJNszcfj1DMSGTwZAUE2gx8ARH1e+lxuRrl7V
iqRnCd0NfzOlJFbhA9iuWaZCmELJiay+xyaIIJTRSqBW+9pZmp7c3nvlWAYa1KuZ
RbWz4nrw9lTGddysHWUm2JjReyHaPAqHa7yb/FsKWOAYLTTpXC0qrH09I/zVl+au
VI2JsCECgYEAt/cGBced3KBU1DnPm6uQRX9GFr3IuoMM1rW+Qw/FRpHGS0yryaaW
Cp3AqN0qmkpBLnnLdD+5VW/kLwAB0SMYw//GUf1RVMOBdXNZtgK3YsyNOezkyGZX
0bpfWHUj+wdIlEReyTg7+8BPv5X3wE2Y8YFmryQGlA+laa90lH2BWnUCgYEA7H0B
vkMJPgc1AUMxVzHUS7oaXNi/zC0tl95P2lTyF+L+kSPJh5zYvgsbDafzLx1VyOIL
Fe+s9sUIlMhAJuA2qcHhC9f6gw1137z47lvstjZyaCt0T/g+OE+tTuDVxdXvtGS9
ABHqM8uYb5eEORWfWw6P5K73gDGFnByhmrjZZf8CgYBzsS8hbWMSv+X5PY4ZiTCG
9D6gyKO23/mwAcXwqLdY5Q4+hq42d8Q+Uu05hTVoqLALSV8w8W5dk6t9/1QlMRw/
Dtiq8VM3qmf89BkEBPtNb/SU7C0I9oveAoY5vBlvoin7zG+LvgjDDzNX+jk/v80i
fE2WcWKNtLVDHKuFQtSZjQKBgCPTLBhuf0/uN5FhZHAZFFgEcUnva966WVXQT7h7
ddE4iefiy/zHPe5MMGT5NFXG0+ACnjtMe59Gae5gB5fcD2vX+weYSFLiDyE9t1gk
hM91oA83xf73VDWjnFV+qeO2bQGe4SLJk/kUtprxEQ60v9dDdXjnKIc6+UqU68ZM
imJxAoGASwoyDEqaiMW4XVhUVtvVSzFl8uRfCs80ZRzQTdF7ypduvtjbKmz4MX5c
roEDY6umGtpVo5Q4J6SZejZoS9ikcG1kcf3khFWyxP2JQMqrAfmQlJmOSQnovbKC
INYvOuvl6jNwH+Dhbz7nYYfQxFJuwkm5sSxLGHAxMStXswwkxSE=
-----END RSA PRIVATE KEY-----"""

    cipher = encode_rsa("hello RSA", pub)
    decode_rsa(cipher, pri)