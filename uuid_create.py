import uuid

# 1. 最常用：加密安全的随机 UUID（v4）
u4 = uuid.uuid4()
print(u4)          # 带连字符，如 'b54ec0bb-4bf2-49b0-b464-dedc8d1d92b0'
print(u4.hex)      # 32 位十六进制字符串，无连字符
print(u4.bytes)    # 16 字节 bytes

# 2. 基于时间戳 + 主机 MAC（v1，注意可能暴露主机信息）
u1 = uuid.uuid1()

# 3. 基于命名空间 + 名称的确定性 UUID（同名同空间结果一致）
u5 = uuid.uuid5(uuid.NAMESPACE_DNS, "example.com")  # SHA-1（推荐）
u3 = uuid.uuid3(uuid.NAMESPACE_DNS, "example.com")  # MD5


