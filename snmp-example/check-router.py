from snmp import Engine
from snmp.security.usm.auth import HmacSha512
from snmp.security.usm.priv import AesCfb128

engine = Engine()
engine.addUser()

localhost = engine.Manager("127.0.0.1")
response = localhost.get("1.3.6.1.2.1.1.4.0", "1.3.6.1.2.1.1.6.0")
print(response)