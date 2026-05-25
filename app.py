from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = "campus_monitor_secret"

DB_NAME = "campus_monitor.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def login_required():
    return "user" in session


def is_admin():
    return session.get("role") == "管理员"


@app.route("/")
def index():
    if not login_required():
        return redirect("/login")
    return redirect("/dashboard")


@app.route("/login", methods=["GET", "POST"])
def login():
    msg = ""

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM user WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        conn.close()

        if user:
            session["user"] = user["username"]
            session["role"] = user["role"]
            return redirect("/dashboard")
        else:
            msg = "用户名或密码错误"

    return render_template("login.html", msg=msg)


@app.route("/register", methods=["GET", "POST"])
def register():
    msg = ""

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        if not username or not password:
            msg = "用户名和密码不能为空"
            return render_template("register.html", msg=msg)

        if password != confirm_password:
            msg = "两次输入的密码不一致"
            return render_template("register.html", msg=msg)

        conn = get_db()
        exists = conn.execute(
            "SELECT * FROM user WHERE username=?",
            (username,)
        ).fetchone()

        if exists:
            conn.close()
            msg = "用户名已存在"
            return render_template("register.html", msg=msg)

        conn.execute("""
            INSERT INTO user(username, password, role)
            VALUES (?, ?, ?)
        """, (username, password, "普通用户"))

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html", msg=msg)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/dashboard")
def dashboard():
    if not login_required():
        return redirect("/login")

    conn = get_db()

    device_total = conn.execute("SELECT COUNT(*) FROM device").fetchone()[0]
    online_total = conn.execute("SELECT COUNT(*) FROM device WHERE status='online'").fetchone()[0]
    offline_total = conn.execute("SELECT COUNT(*) FROM device WHERE status='offline'").fetchone()[0]
    alert_total = conn.execute("SELECT COUNT(*) FROM alert WHERE status='未处理'").fetchone()[0]

    latest_alerts = conn.execute("""
        SELECT alert.*, device.name AS device_name
        FROM alert
        LEFT JOIN device ON alert.device_id = device.id
        ORDER BY alert.create_time DESC
        LIMIT 6
    """).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        device_total=device_total,
        online_total=online_total,
        offline_total=offline_total,
        alert_total=alert_total,
        latest_alerts=latest_alerts
    )


@app.route("/devices")
def devices():
    if not login_required():
        return redirect("/login")

    conn = get_db()
    devices = conn.execute("SELECT * FROM device ORDER BY id DESC").fetchall()
    conn.close()

    return render_template("devices.html", devices=devices)


@app.route("/device/add", methods=["GET", "POST"])
def device_add():
    if not login_required():
        return redirect("/login")

    if not is_admin():
        return render_template("no_permission.html")

    if request.method == "POST":
        name = request.form.get("name")
        ip = request.form.get("ip")
        device_type = request.form.get("type")
        location = request.form.get("location")

        conn = get_db()
        conn.execute("""
            INSERT INTO device(name, ip, type, location, status)
            VALUES (?, ?, ?, ?, ?)
        """, (name, ip, device_type, location, "unknown"))
        conn.commit()
        conn.close()

        return redirect("/devices")

    return render_template("device_add.html")


@app.route("/device/delete/<int:device_id>")
def device_delete(device_id):
    if not login_required():
        return redirect("/login")

    if not is_admin():
        return render_template("no_permission.html")

    conn = get_db()
    conn.execute("DELETE FROM device WHERE id=?", (device_id,))
    conn.execute("DELETE FROM monitor_data WHERE device_id=?", (device_id,))
    conn.execute("DELETE FROM alert WHERE device_id=?", (device_id,))
    conn.commit()
    conn.close()

    return redirect("/devices")


@app.route("/alerts")
def alerts():
    if not login_required():
        return redirect("/login")

    conn = get_db()
    alerts = conn.execute("""
        SELECT alert.*, device.name AS device_name, device.ip
        FROM alert
        LEFT JOIN device ON alert.device_id = device.id
        ORDER BY alert.create_time DESC
    """).fetchall()
    conn.close()

    return render_template("alerts.html", alerts=alerts)


@app.route("/alert/handle/<int:alert_id>")
def alert_handle(alert_id):
    if not login_required():
        return redirect("/login")

    if not is_admin():
        return render_template("no_permission.html")

    conn = get_db()
    conn.execute("UPDATE alert SET status='已处理' WHERE id=?", (alert_id,))
    conn.commit()
    conn.close()

    return redirect("/alerts")


@app.route("/history")
def history():
    if not login_required():
        return redirect("/login")

    conn = get_db()
    history_data = conn.execute("""
        SELECT monitor_data.*, device.name AS device_name
        FROM monitor_data
        LEFT JOIN device ON monitor_data.device_id = device.id
        ORDER BY monitor_data.collect_time DESC
        LIMIT 100
    """).fetchall()
    conn.close()

    return render_template("history.html", history_data=history_data)


@app.route("/tests")
def tests():
    if not login_required():
        return redirect("/login")

    if not is_admin():
        return render_template("no_permission.html")

    conn = get_db()

    test_cases = conn.execute("""
        SELECT * FROM test_case
        ORDER BY id ASC
    """).fetchall()

    total = conn.execute("SELECT COUNT(*) FROM test_case").fetchone()[0]
    passed = conn.execute("SELECT COUNT(*) FROM test_case WHERE status='通过'").fetchone()[0]
    failed = conn.execute("SELECT COUNT(*) FROM test_case WHERE status='失败'").fetchone()[0]
    untested = conn.execute("SELECT COUNT(*) FROM test_case WHERE status='未测试'").fetchone()[0]

    conn.close()

    pass_rate = 0
    if total > 0:
        pass_rate = round(passed / total * 100, 2)

    return render_template(
        "tests.html",
        test_cases=test_cases,
        total=total,
        passed=passed,
        failed=failed,
        untested=untested,
        pass_rate=pass_rate
    )


@app.route("/collect")
def collect():
    if not login_required():
        return redirect("/login")

    if not is_admin():
        return render_template("no_permission.html")

    conn = get_db()
    devices = conn.execute("SELECT * FROM device").fetchall()

    for device in devices:
        cpu = random.randint(5, 95)
        memory = random.randint(10, 92)
        bandwidth = random.randint(1, 120)

        if device["ip"] == "10.255.255.1":
            status = "offline"
        else:
            status = random.choice(["online", "online", "online", "offline"])

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn.execute("""
            INSERT INTO monitor_data(device_id, cpu_usage, memory_usage, bandwidth, status, collect_time)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (device["id"], cpu, memory, bandwidth, status, now))

        conn.execute(
            "UPDATE device SET status=? WHERE id=?",
            (status, device["id"])
        )

        if status == "offline":
            conn.execute("""
                INSERT INTO alert(device_id, level, content, status, create_time)
                VALUES (?, ?, ?, ?, ?)
            """, (device["id"], "严重", "设备离线，请检查网络连接", "未处理", now))

        if cpu > 80:
            conn.execute("""
                INSERT INTO alert(device_id, level, content, status, create_time)
                VALUES (?, ?, ?, ?, ?)
            """, (device["id"], "警告", f"CPU 使用率过高：{cpu}%", "未处理", now))

        if memory > 80:
            conn.execute("""
                INSERT INTO alert(device_id, level, content, status, create_time)
                VALUES (?, ?, ?, ?, ?)
            """, (device["id"], "警告", f"内存使用率过高：{memory}%", "未处理", now))

    conn.commit()
    conn.close()

    return redirect("/dashboard")


@app.route("/api/dashboard/chart")
def dashboard_chart():
    if not login_required():
        return jsonify({"time": [], "cpu": [], "memory": [], "bandwidth": []})

    conn = get_db()
    rows = conn.execute("""
        SELECT collect_time,
               AVG(cpu_usage) AS cpu,
               AVG(memory_usage) AS memory,
               AVG(bandwidth) AS bandwidth
        FROM monitor_data
        GROUP BY collect_time
        ORDER BY collect_time DESC
        LIMIT 10
    """).fetchall()
    conn.close()

    rows = list(reversed(rows))

    return jsonify({
        "time": [r["collect_time"][-8:] for r in rows],
        "cpu": [round(r["cpu"], 2) for r in rows],
        "memory": [round(r["memory"], 2) for r in rows],
        "bandwidth": [round(r["bandwidth"], 2) for r in rows]
    })


if __name__ == "__main__":
    app.run(debug=True)