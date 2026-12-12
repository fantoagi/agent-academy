"""P02: MCP 工具协议 + SQLite Checkpoint 断点恢复 + 幂等防重 Agent"""
import argparse
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
import urllib.request

DB_PATH = "p02_state.db"
API_KEY = os.getenv("OPENAI_API_KEY", "")
BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


class StdioMCPClient:
    def __init__(self, server_script: str):
        self.proc = subprocess.Popen(
            [sys.executable, server_script],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
        )
        self._id = 0

    def request(self, method: str, params: dict | None = None) -> dict:
        self._id += 1
        payload = {"jsonrpc": "2.0", "id": self._id, "method": method, "params": params or {}}
        self.proc.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
        self.proc.stdin.flush()
        line = self.proc.stdout.readline()
        return json.loads(line)["result"]

    def close(self):
        self.proc.terminate()


def init_checkpoints():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS checkpoints (
            run_id TEXT PRIMARY KEY,
            step INTEGER NOT NULL,
            messages_json TEXT NOT NULL,
            status TEXT NOT NULL
        )"""
    )
    conn.commit()
    return conn


def save_checkpoint(conn, run_id: str, step: int, messages: list, status: str):
    conn.execute(
        "INSERT OR REPLACE INTO checkpoints(run_id, step, messages_json, status) VALUES (?, ?, ?, ?)",
        (run_id, step, json.dumps(messages, ensure_ascii=False), status),
    )
    conn.commit()


def load_checkpoint(conn, run_id: str):
    row = conn.execute("SELECT step, messages_json, status FROM checkpoints WHERE run_id = ?", (run_id,)).fetchone()
    if not row:
        return None
    return {"step": row[0], "messages": json.loads(row[1]), "status": row[2]}


def make_idempotency_key(run_id: str, order_id: str) -> str:
    return hashlib.sha256(f"{run_id}:{order_id}:refund".encode()).hexdigest()[:16]


def run_demo_flow(run_id: str, simulate_crash: bool, resume: bool):
    conn = init_checkpoints()
    server_path = os.path.join(os.path.dirname(__file__), "mcp_server.py")
    mcp = StdioMCPClient(server_path)
    try:
        tools = mcp.request("tools/list")["tools"]
        print(f"[MCP] 已发现 {len(tools)} 个工具: {[t['name'] for t in tools]}")

        cp = load_checkpoint(conn, run_id) if resume else None
        if cp:
            step = cp["step"]
            messages = cp["messages"]
            print(f"[Checkpoint] 从 run_id={run_id} 第 {step} 步恢复（历史消息 {len(messages)} 条）")
        else:
            step = 0
            messages = [{"role": "user", "content": "帮我给订单 ORD-8821 办理退款"}]

        if step < 1:
            order = mcp.request("tools/call", {"name": "get_order", "arguments": {"order_id": "ORD-8821"}})
            messages.append({"role": "tool", "name": "get_order", "content": json.dumps(order, ensure_ascii=False)})
            step = 1
            save_checkpoint(conn, run_id, step, messages, "running")
            print(f"[Step 1] 查询订单完成并落盘 Checkpoint -> {order}")
            if simulate_crash:
                print("[CRASH] 模拟进程在第 1 步后异常中断！请使用 --resume 重新运行验证断点恢复。")
                return

        if step < 2:
            idem_key = make_idempotency_key(run_id, "ORD-8821")
            res1 = mcp.request(
                "tools/call",
                {"name": "issue_refund", "arguments": {"order_id": "ORD-8821", "amount": 299.0, "idempotency_key": idem_key}},
            )
            # 刻意重复发送一次相同 idempotency_key，验证不会二次扣款
            res2 = mcp.request(
                "tools/call",
                {"name": "issue_refund", "arguments": {"order_id": "ORD-8821", "amount": 299.0, "idempotency_key": idem_key}},
            )
            messages.append({"role": "tool", "name": "issue_refund", "content": json.dumps(res1, ensure_ascii=False)})
            step = 2
            save_checkpoint(conn, run_id, step, messages, "completed")
            print(f"[Step 2] 首次退款执行 -> {res1}")
            print(f"[Step 2] 重复重试拦截（幂等防重）-> {res2}")
            print(f"[Done] run_id={run_id} 已完成并持久化 Checkpoint。")
    finally:
        mcp.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="P02 MCP + Checkpoint 断点恢复实战")
    parser.add_argument("--run-id", default="run-demo-001")
    parser.add_argument("--simulate-crash", action="store_true", help="在第 1 步落盘后模拟崩溃")
    parser.add_argument("--resume", action="store_true", help="从 SQLite Checkpoint 断点恢复")
    args = parser.parse_args()
    run_demo_flow(args.run_id, args.simulate_crash, args.resume)
