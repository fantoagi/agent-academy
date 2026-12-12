"""P02 最小化 MCP 风格 JSON-RPC 2.0 Stdio 工具服务端（含幂等防重）"""
import json
import sqlite3
import sys

DB_PATH = "p02_state.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS refunds (
            idempotency_key TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            amount REAL NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    conn.commit()
    return conn


ORDERS = {
    "ORD-8821": {"order_id": "ORD-8821", "amount": 299.0, "status": "delivered", "days_since_delivery": 3},
    "ORD-9002": {"order_id": "ORD-9002", "amount": 1599.0, "status": "delivered", "days_since_delivery": 21},
}

TOOLS = [
    {
        "name": "get_order",
        "description": "查询订单金额、状态与签收天数（只读）",
        "inputSchema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
    {
        "name": "issue_refund",
        "description": "执行订单退款（写操作，强制要求 idempotency_key 防重复扣款）",
        "inputSchema": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"},
                "amount": {"type": "number"},
                "idempotency_key": {"type": "string"},
            },
            "required": ["order_id", "amount", "idempotency_key"],
        },
    },
]


def handle_call(name: str, args: dict) -> dict:
    if name == "get_order":
        order = ORDERS.get(args.get("order_id", ""))
        return order if order else {"error": "ORDER_NOT_FOUND"}

    if name == "issue_refund":
        key = args.get("idempotency_key")
        order_id = args.get("order_id")
        amount = float(args.get("amount", 0))
        if not key:
            return {"error": "MISSING_IDEMPOTENCY_KEY"}
        if amount > 500:
            return {"error": "APPROVAL_REQUIRED", "reason": "超过 500 元退款红线，需人工审批"}
        conn = init_db()
        cur = conn.execute("SELECT order_id, amount FROM refunds WHERE idempotency_key = ?", (key,))
        existing = cur.fetchone()
        if existing:
            return {"status": "idempotent_replay", "order_id": existing[0], "amount": existing[1], "deduplicated": True}
        conn.execute("INSERT INTO refunds(idempotency_key, order_id, amount) VALUES (?, ?, ?)", (key, order_id, amount))
        conn.commit()
        return {"status": "refunded", "order_id": order_id, "amount": amount, "deduplicated": False}

    return {"error": f"UNKNOWN_TOOL: {name}"}


def main():
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        req = json.loads(raw)
        req_id = req.get("id")
        method = req.get("method")
        if method == "tools/list":
            resp = {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
        elif method == "tools/call":
            params = req.get("params", {})
            result = handle_call(params.get("name", ""), params.get("arguments", {}))
            resp = {"jsonrpc": "2.0", "id": req_id, "result": result}
        else:
            resp = {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "Method not found"}}
        sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
