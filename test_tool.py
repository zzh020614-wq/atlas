from tool import policy_check, get_account_status, retrieve, build_messages

def test_policy_explicit_request():
    # 必定命中 explicit_request 的硬关键词,只走规则层,不碰模型
    assert policy_check("我要转人工") == "explicit_request"


def test_policy_abuse_or_distress():
    assert policy_check("你们就是垃圾") == "abuse_or_distress"


def test_policy_sensitive_action():
    assert policy_check("我要退款") == "sensitive_action"

def test_get_account_status_exist():
    assert get_account_status("u_1002")["status"] == "已锁定(连续登录失败)"

def test_get_account_status_unexist():
    assert get_account_status("u_9999") == "查无此人"

def test_retrieve_match():
    assert retrieve("怎么退款")[0][0]["title"] == "退款政策"

def test_retrieve_none():
    assert retrieve("今天天气怎么样") == []

def test_build_message_success():
    retrieved = [
        ({"title": "退款政策", "text": "7天内可申请退款"}, 0.86),
        ({"title": "发票政策", "text": "发票可以在后台申请"}, 0.42),
    ]
    assert "你好" in build_messages("你好", retrieved)[1]["content"]
    assert "7天内可申请退款" in build_messages("你好", retrieved)[1]["content"]
