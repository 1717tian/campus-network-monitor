* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: "Microsoft YaHei", Arial, sans-serif;
    background: radial-gradient(circle at top left, #1e3a8a, #020617 45%, #000 100%);
    color: #e5e7eb;
    min-height: 100vh;
}

.layout {
    display: flex;
    min-height: 100vh;
}

.sidebar {
    width: 260px;
    background: rgba(15, 23, 42, 0.88);
    border-right: 1px solid rgba(59, 130, 246, 0.35);
    backdrop-filter: blur(16px);
    padding: 24px 18px;
}

.logo {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 36px;
}

.logo-icon {
    width: 46px;
    height: 46px;
    border-radius: 14px;
    background: linear-gradient(135deg, #06b6d4, #7c3aed);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: bold;
    box-shadow: 0 0 24px rgba(34, 211, 238, 0.7);
}

.logo h2 {
    font-size: 20px;
}

.logo p {
    color: #94a3b8;
    font-size: 12px;
}

.sidebar nav a {
    display: block;
    text-decoration: none;
    color: #cbd5e1;
    padding: 14px 16px;
    margin-bottom: 10px;
    border-radius: 12px;
    transition: 0.25s;
}

.sidebar nav a:hover {
    background: linear-gradient(90deg, rgba(37, 99, 235, 0.7), rgba(124, 58, 237, 0.55));
    color: #fff;
    box-shadow: 0 0 18px rgba(37, 99, 235, 0.45);
}

.main {
    flex: 1;
    padding: 24px;
}

.topbar {
    height: 88px;
    background: rgba(15, 23, 42, 0.7);
    border: 1px solid rgba(59, 130, 246, 0.28);
    border-radius: 22px;
    padding: 18px 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    backdrop-filter: blur(14px);
    margin-bottom: 24px;
}

.topbar h1 {
    font-size: 26px;
}

.topbar p {
    color: #94a3b8;
    margin-top: 4px;
}

.user-box {
    padding: 10px 16px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.25);
    border: 1px solid rgba(96, 165, 250, 0.35);
}

.cards {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 18px;
    margin-bottom: 22px;
}

.card {
    background: rgba(15, 23, 42, 0.72);
    border: 1px solid rgba(59, 130, 246, 0.28);
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 0 30px rgba(15, 23, 42, 0.5);
}

.card span {
    color: #94a3b8;
}

.card strong {
    display: block;
    margin-top: 12px;
    font-size: 34px;
    color: #38bdf8;
}

.green {
    color: #22c55e !important;
}

.red {
    color: #ef4444 !important;
}

.orange {
    color: #f97316 !important;
}

.grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
    margin-bottom: 22px;
}

.panel {
    background: rgba(15, 23, 42, 0.74);
    border: 1px solid rgba(59, 130, 246, 0.25);
    border-radius: 22px;
    padding: 22px;
    box-shadow: 0 0 30px rgba(2, 6, 23, 0.45);
}

.center-panel {
    text-align: center;
    padding: 60px;
}

.panel h3 {
    margin-bottom: 18px;
    color: #e0f2fe;
}

.panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.chart {
    height: 330px;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th {
    color: #93c5fd;
    font-weight: 500;
    background: rgba(30, 41, 59, 0.75);
}

td, th {
    padding: 14px;
    border-bottom: 1px solid rgba(148, 163, 184, 0.15);
    text-align: left;
}

tr:hover {
    background: rgba(37, 99, 235, 0.12);
}

.btn,
.btn-small,
.form button {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white;
    text-decoration: none;
    border: none;
    border-radius: 12px;
    padding: 10px 16px;
    cursor: pointer;
    box-shadow: 0 0 18px rgba(59, 130, 246, 0.35);
    display: inline-block;
}

.btn-small {
    padding: 7px 12px;
    font-size: 13px;
}

.delete {
    color: #f87171;
    text-decoration: none;
}

.tag {
    padding: 5px 10px;
    border-radius: 999px;
    font-size: 13px;
}

.green-bg {
    background: rgba(34, 197, 94, 0.18);
    color: #4ade80;
}

.red-bg {
    background: rgba(239, 68, 68, 0.18);
    color: #f87171;
}

.gray-bg {
    background: rgba(148, 163, 184, 0.18);
    color: #cbd5e1;
}

.muted {
    color: #94a3b8;
}

.form-panel {
    max-width: 560px;
}

.form {
    display: flex;
    flex-direction: column;
    gap: 14px;
}

.form label {
    color: #93c5fd;
}

.form input,
.form select {
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(96, 165, 250, 0.35);
    color: #e5e7eb;
    border-radius: 12px;
    padding: 13px;
    outline: none;
}

.form input:focus,
.form select:focus {
    border-color: #38bdf8;
    box-shadow: 0 0 14px rgba(56, 189, 248, 0.35);
}