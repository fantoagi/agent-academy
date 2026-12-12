"""P03: 上下文工程（Prefix KV Cache 友好结构）+ 双时态记忆引擎"""
import json
import sqlite3
from datetime import datetime, timezone

DB_PATH = "p03_memory.db"


class BitemporalMemory:
    """双时态记忆库：区分事实生效时间 (valid_from/valid_to) 与系统记录时间 (recorded_at/invalidated_at)"""

    def __init__(self, db_path: str = DB_PATH):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            """CREATE TABLE IF NOT EXISTS facts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                entity TEXT NOT NULL,
                attr TEXT NOT NULL,
                value TEXT NOT NULL,
                valid_from TEXT NOT NULL,
                valid_to TEXT,
                recorded_at TEXT NOT NULL,
                invalidated_at TEXT
            )"""
        )
        self.conn.commit()

    def upsert_fact(self, entity: str, attr: str, value: str, valid_from: str):
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        # 1. 将旧的有效事实标记为失效（保留审计历史，不直接覆盖删除）
        self.conn.execute(
            """UPDATE facts SET valid_to = ?, invalidated_at = ?
               WHERE entity = ? AND attr = ? AND invalidated_at IS NULL""",
            (valid_from, now, entity, attr),
        )
        # 2. 写入新事实
        self.conn.execute(
            """INSERT INTO facts(entity, attr, value, valid_from, valid_to, recorded_at, invalidated_at)
               VALUES (?, ?, ?, ?, NULL, ?, NULL)""",
            (entity, attr, value, valid_from, now),
        )
        self.conn.commit()

    def get_active_facts(self, entity: str) -> list[dict]:
        rows = self.conn.execute(
            "SELECT attr, value, valid_from FROM facts WHERE entity = ? AND invalidated_at IS NULL",
            (entity,),
        ).fetchall()
        return [{"attr": r[0], "value": r[1], "valid_from": r[2]} for r in rows]

    def get_audit_history(self, entity: str, attr: str) -> list[dict]:
        rows = self.conn.execute(
            "SELECT value, valid_from, valid_to, invalidated_at FROM facts WHERE entity = ? AND attr = ? ORDER BY id",
            (entity, attr),
        ).fetchall()
        return [
            {"value": r[0], "valid_from": r[1], "valid_to": r[2], "invalidated_at": r[3]}
            for r in rows
        ]


STATIC_SYSTEM_PROMPT = (
    "你是企业级 AI Agent 架构助手。严格遵守输出规范与安全边界。"
    + " [固定领域知识规范与工具定义块] " * 40
)


def estimate_prefix_cache_ratio(prev_prompt: str, curr_prompt: str) -> float:
    common = 0
    for a, b in zip(prev_prompt, curr_prompt):
        if a == b:
            common += 1
        else:
            break
    return round((common / max(1, len(curr_prompt))) * 100, 1)


def build_bad_prompt(now_str: str, memories: list, user_msg: str) -> str:
    # 反例：把动态时间与动态记忆塞在 System Prompt 最前面 -> 每轮都会击穿 KV Cache！
    return f"[当前时间:{now_str}] [记忆:{json.dumps(memories, ensure_ascii=False)}]\n{STATIC_SYSTEM_PROMPT}\nUser: {user_msg}"


def build_good_prompt(now_str: str, memories: list, user_msg: str) -> str:
    # 正例：静态规则与工具定义绝对固定在前缀，动态时间与记忆严格放在尾部
    return f"{STATIC_SYSTEM_PROMPT}\n[尾部动态上下文 时间:{now_str} 记忆:{json.dumps(memories, ensure_ascii=False)}]\nUser: {user_msg}"


def main():
    mem = BitemporalMemory()
    mem.upsert_fact("user_fanto", "preferred_framework", "LangGraph", valid_from="2026-01-15")
    mem.upsert_fact("user_fanto", "preferred_framework", "原生 Loop + MCP", valid_from="2026-11-01")
    mem.upsert_fact("user_fanto", "target_latency_ms", "< 300ms", valid_from="2026-10-01")

    active = mem.get_active_facts("user_fanto")
    history = mem.get_audit_history("user_fanto", "preferred_framework")
    print("=== 1. 双时态记忆：当前生效事实（零冲突）===")
    print(json.dumps(active, ensure_ascii=False, indent=2))
    print("\n=== 2. 双时态记忆：完整变更审计轨迹 ===")
    print(json.dumps(history, ensure_ascii=False, indent=2))

    p1_bad = build_bad_prompt("2026-12-13T03:00:01", active, "帮我检查 KV Cache 命中率")
    p2_bad = build_bad_prompt("2026-12-13T03:00:19", active, "下一步怎么优化长记忆？")

    p1_good = build_good_prompt("2026-12-13T03:00:01", active, "帮我检查 KV Cache 命中率")
    p2_good = build_good_prompt("2026-12-13T03:00:19", active, "下一步怎么优化长记忆？")

    print("\n=== 3. Prefix KV Cache 命中率对比（第 2 轮复用第 1 轮前缀）===")
    print(f"× 反例（动态内容放头部）前缀命中率: {estimate_prefix_cache_ratio(p1_bad, p2_bad)}%")
    print(f"√ 正例（静态前缀固定）  前缀命中率: {estimate_prefix_cache_ratio(p1_good, p2_good)}%")


if __name__ == "__main__":
    main()
