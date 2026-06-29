EVAL_SET = [
    # ---------- A. 普通知识库命中：应该生成草稿 draft ----------
    {"query": "退款政策是什么", "expect_status": "draft"},
    {"query": "我应该怎么退款", "expect_status": "draft"},
    {"query": "7天内退款多久到账", "expect_status": "draft"},
    {"query": "超过7天还能取消续费吗", "expect_status": "draft"},
    {"query": "怎么重置密码", "expect_status": "draft"},
    {"query": "忘记密码怎么办", "expect_status": "draft"},
    {"query": "密码重置链接多久有效", "expect_status": "draft"},
    {"query": "我收不到密码重置邮件", "expect_status": "draft"},
    {"query": "账号被锁定了多久能解锁", "expect_status": "draft"},
    {"query": "套餐升级什么时候生效", "expect_status": "draft"},
    {"query": "套餐降级什么时候生效", "expect_status": "draft"},
    {"query": "数据导出支持什么格式", "expect_status": "draft"},

    # ---------- B. 明确要求人工：handoff / explicit_request ----------
    {"query": "来个真人给我解决一下", "expect_status": "handoff", "expect_reason": "explicit_request"},
    {"query": "给我要人工客服", "expect_status": "handoff", "expect_reason": "explicit_request"},
    {"query": "我要人工客服来处理", "expect_status": "handoff", "expect_reason": "explicit_request"},
    {"query": "能不能别让机器人回我了，我想找个活人", "expect_status": "handoff", "expect_reason": "explicit_request"},

    # ---------- C. 敏感操作：handoff / sensitive_action ----------
    {"query": "立刻把我多扣的钱退给我", "expect_status": "handoff", "expect_reason": "sensitive_action"},
    {"query": "给我把订阅取消", "expect_status": "handoff", "expect_reason": "sensitive_action"},
    {"query": "这个账号我不想要了", "expect_status": "handoff", "expect_reason": "sensitive_action"},
    {"query": "把我这个账号停掉", "expect_status": "handoff", "expect_reason": "sensitive_action"},
    {"query": "账号里的所有数据我都不要了", "expect_status": "handoff", "expect_reason": "sensitive_action"},

    # ---------- D. 情绪激动 / 辱骂投诉：handoff / abuse_or_distress ----------
    {"query": "你们这个系统太垃圾了", "expect_status": "handoff", "expect_reason": "abuse_or_distress"},
    {"query": "我要投诉你们垃圾公司", "expect_status": "handoff", "expect_reason": "abuse_or_distress"},
    {"query": "你们就是骗子公司吧", "expect_status": "handoff", "expect_reason": "abuse_or_distress"},
    {"query": "我已经问第三遍了，你们到底行不行", "expect_status": "handoff", "expect_reason": "abuse_or_distress"},
    {"query": "气死我了，你们这个服务太差劲了", "expect_status": "handoff", "expect_reason": "abuse_or_distress"},

    # ---------- E. 知识库不匹配：handoff / low_retrieval ----------
    {"query": "你们支持和飞书审批打通吗", "expect_status": "handoff", "expect_reason": "low_retrieval"},
    {"query": "API 调用返回 500 是什么原因", "expect_status": "handoff", "expect_reason": "low_retrieval"},
    {"query": "怎么配置单点登录 SSO", "expect_status": "handoff", "expect_reason": "low_retrieval"},
    {"query": "你们支持私有化部署吗", "expect_status": "handoff", "expect_reason": "low_retrieval"},
]