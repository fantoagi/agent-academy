"""P01: 100 行零框架 AI Agent Runtime Loop（支持任意 OpenAI 兼容接口）"""
import json
import os
import sys
import urllib.request

API_KEY = os.getenv("OPENAI_API_KEY", "")
BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


def calc_monthly_token_cost(dau: int, steps: int, tokens_per_step: int = 1200, price_per_1m: float = 1.5) -> dict:
    monthly_tokens = dau * steps * tokens_per_step * 30
    cost_usd = round((monthly_tokens / 1_000_000) * price_per_1m, 2)
    return {"monthly_tokens": monthly_tokens, "estimated_monthly_usd": cost_usd}


TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "calc_monthly_token_cost",
            "description": "估算 AI Agent 月度 Token 消耗与美元成本",
            "parameters": {
                "type": "object",
                "properties": {
                    "dau": {"type": "integer", "description": "日活跃用户数"},
                    "steps": {"type": "integer", "description": "每用户平均 ReAct 步数"},
                    "tokens_per_step": {"type": "integer", "default": 1200},
                    "price_per_1m": {"type": "number", "default": 1.5},
                },
                "required": ["dau", "steps"],
            },
        },
    }
]

TOOL_REGISTRY = {"calc_monthly_token_cost": calc_monthly_token_cost}


def chat_completion(messages: list) -> dict:
    req = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=json.dumps({"model": MODEL, "messages": messages, "tools": TOOLS_SCHEMA}).encode("utf-8"),
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_agent(user_goal: str, max_steps: int = 6) -> str:
    if not API_KEY:
        raise SystemExit("请先设置环境变量 OPENAI_API_KEY")
    messages = [
        {"role": "system", "content": "你是严谨的 AI Agent 架构助手，优先使用工具完成精确计算。"},
        {"role": "user", "content": user_goal},
    ]
    for step in range(1, max_steps + 1):
        data = chat_completion(messages)
        msg = data["choices"][0]["message"]
        messages.append(msg)
        tool_calls = msg.get("tool_calls") or []
        if not tool_calls:
            return msg.get("content", "")
        for call in tool_calls:
            fn_name = call["function"]["name"]
            try:
                args = json.loads(call["function"]["arguments"])
                result = TOOL_REGISTRY[fn_name](**args)
                obs = json.dumps(result, ensure_ascii=False)
            except Exception as exc:
                obs = json.dumps({"error": str(exc)}, ensure_ascii=False)
            print(f"[Step {step}] Tool={fn_name} -> Observation={obs}")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": obs})
    raise RuntimeError(f"超过最大步数限制 ({max_steps})，已触发熔断。")


if __name__ == "__main__":
    goal = sys.argv[1] if len(sys.argv) > 1 else "帮我估算 DAU 5000、每用户 6 步 ReAct 的月度成本"
    print("\n=== Final Answer ===\n" + run_agent(goal))
