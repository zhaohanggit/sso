from Crypto.PublicKey import RSA

def generate_rsa_keypair(bits: int = 2048) -> tuple[str, str]:
    """
    生成 RSA 密钥对
    :param bits: 密钥长度，默认 2048
    :return: (公钥 PEM 字符串, 私钥 PEM 字符串)
    """
    key = RSA.generate(bits)
    private_pem = key.export_key().decode('utf-8')   # PKCS#8 格式
    public_pem = key.publickey().export_key().decode('utf-8')
    return public_pem, private_pem


# ----------------- demo -----------------
if __name__ == '__main__':
    pub, pri = generate_rsa_keypair()
    print('=== 公钥 ===')
    print(pub)
    print('=== 私钥 ===')
    print(pri)