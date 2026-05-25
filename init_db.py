import sqlite3

conn = sqlite3.connect("campus_monitor.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT '普通用户'
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS device (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    ip TEXT NOT NULL,
    type TEXT NOT NULL,
    location TEXT,
    status TEXT DEFAULT 'unknown'
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS monitor_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id INTEGER,
    cpu_usage REAL,
    memory_usage REAL,
    bandwidth REAL,
    status TEXT,
    collect_time TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS alert (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id INTEGER,
    level TEXT,
    content TEXT,
    status TEXT DEFAULT '未处理',
    create_time TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS test_case (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_no TEXT NOT NULL UNIQUE,
    module TEXT NOT NULL,
    title TEXT NOT NULL,
    input_data TEXT,
    expected_result TEXT,
    actual_result TEXT,
    status TEXT DEFAULT '未测试',
    test_time TEXT
)
""")

cursor.execute("""
INSERT INTO user(username, password, role)
SELECT 'admin', '123456', '管理员'
WHERE NOT EXISTS (
    SELECT 1 FROM user WHERE username='admin'
)
""")

sample_devices = [
    ("核心交换机", "192.168.10.1", "交换机", "网络中心机房", "online"),
    ("本地测试服务器", "127.0.0.1", "服务器", "本机模拟环境", "online"),
    ("模拟离线设备", "10.255.255.1", "服务器", "本机模拟环境", "offline"),
]

for item in sample_devices:
    cursor.execute("""
        INSERT INTO device(name, ip, type, location, status)
        SELECT ?, ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM device WHERE ip=?
        )
    """, (*item, item[1]))

sample_cases = [
    ("TC001", "登录模块", "管理员正确登录", "admin / 123456", "登录成功进入首页", "登录成功进入首页", "通过"),
    ("TC002", "登录模块", "错误密码登录", "admin / 111111", "提示用户名或密码错误", "提示用户名或密码错误", "通过"),
    ("TC003", "注册模块", "普通用户注册", "test / 123456", "注册成功并跳转登录页", "注册成功并跳转登录页", "通过"),
    ("TC004", "设备管理模块", "管理员添加设备", "设备名称、IP、类型、位置", "设备成功添加到列表", "设备成功添加到列表", "通过"),
    ("TC005", "权限管理模块", "普通用户删除设备", "普通用户访问删除接口", "提示权限不足", "提示权限不足", "通过"),
    ("TC006", "告警模块", "CPU 超过 80%", "模拟采集 CPU > 80%", "系统生成 CPU 告警", "系统生成 CPU 告警", "通过"),
    ("TC007", "告警模块", "设备离线检测", "模拟离线设备", "系统生成离线告警", "系统生成离线告警", "通过"),
    ("TC008", "历史数据模块", "查看历史采集记录", "进入历史数据页面", "展示最近100条采集数据", "展示最近100条采集数据", "通过"),
]

for case in sample_cases:
    cursor.execute("""
        INSERT INTO test_case(case_no, module, title, input_data, expected_result, actual_result, status, test_time)
        SELECT ?, ?, ?, ?, ?, ?, ?, datetime('now', 'localtime')
        WHERE NOT EXISTS (
            SELECT 1 FROM test_case WHERE case_no=?
        )
    """, (*case, case[0]))

conn.commit()
conn.close()

print("数据库初始化完成")