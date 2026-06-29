# Atlas — 客服工单辅助 Agent

基于 RAG + 工具调用的客服工单处理 agent,自动起草回复或转人工。

## 处理流程
工单 → 安全闸(policy_check) → 工具调用 / 知识库 RAG → 回复草稿 / 转人工

## 运行
1. `python3 -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. 复制 `.env.example` 为 `.env`,填入你的 DEEPSEEK_API_KEY
4. `python tool.py`
## 项目文件
- tool.py: 主程序(handle_ticket 总入口)
- eval_atlas.py: 评测脚本
- KNOWN_ISSUES.md: 已知缺陷与演进方向
