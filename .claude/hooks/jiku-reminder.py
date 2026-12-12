#!/usr/bin/env python3
"""研究の文章に関わる依頼を検出し、点検の指示を差し込む。

UserPromptSubmit フックとして動く。標準入力の JSON から prompt を読み、
- KEYWORDS に当てはまれば、研究の軸の番人（research-compass）の基準で点検するよう促す。
- さらに PANEL_DOCS（論文などの文書）と PANEL_ACTIONS（確かめる・点検するなどの動詞）の
  両方を含めば、6人の点検パネル（/zenin）を自動で起動するよう指示する。
  メッセージに OPT_OUT の語を含めると、パネルは起動しない。
"""
import json
import sys

KEYWORDS = [
    "論文", "研究書", "紀要", "投稿", "査読", "草稿", "原稿",
    "申請", "調書", "科研", "研究計画", "研究設計", "研究テーマ",
    "先行研究", "学会", "発表要旨", "抄録", "研究概要", "業績",
    "授業計画", "シラバス",
]

# 6人の点検パネルを起動する条件（文書の語と、点検を頼む語の両方を含むとき）
PANEL_DOCS = ["論文", "草稿", "原稿", "紀要", "投稿", "研究書", "申請書", "調書"]
PANEL_ACTIONS = [
    "確か", "確認", "点検", "チェック", "見て", "読んで", "査読",
    "レビュー", "添削", "講評", "意見", "ずれ",
]
OPT_OUT = ["パネルなし", "単独で"]

PANEL = (
    "【6人の点検パネル】この依頼は論文・草稿の点検にあたる。"
    "`.claude/skills/zenin/SKILL.md` の手順に従い、6人の担当"
    "（research-compass, aesthetics-scholar, bibliography-checker, "
    "methods-reviewer, design-practitioner, grant-reviewer）を"
    "一つの応答の中で並行して起動し、指摘を一つにまとめること。"
    "点検する草稿がまだ示されていなければ、先に何を点検するかを尋ねること。"
    "依頼が草稿の点検ではない場合（例：論文の書き方の一般的な質問）は、この指示は無視してよい。"
)

REMINDER = (
    "【研究の軸の番人】この依頼は研究上の文章に関わる可能性がある。"
    "`.claude/agents/research-compass.md` と `research/profile.md` を基準に、"
    "監視する6項目（①軸への接続 ②言い過ぎ ③判断する主体 ④用語の揺れ "
    "⑤未確認・未読の文献 ⑥二重役割と倫理）と「足りない要点」を点検すること。"
    "文章を書く・直す作業では軸と用語の使い分けに沿って書き、"
    "作業の最後に「いちばん注意すべき一点」と、足りない要点があれば"
    "「この要点が足りません」として短く添えること。"
    "研究の文章に関係のない依頼であれば、この指示は無視してよい。"
)


def main():
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return
    prompt = data.get("prompt") or ""
    head = prompt.lstrip()
    if head.startswith(("/jiku", "/zenin")):
        return
    is_slash = head.startswith("/")
    wants_panel = (
        not is_slash
        and any(d in prompt for d in PANEL_DOCS)
        and any(a in prompt for a in PANEL_ACTIONS)
        and not any(o in prompt for o in OPT_OUT)
    )
    if wants_panel:
        context = PANEL + "\n" + REMINDER
    elif any(k in prompt for k in KEYWORDS):
        context = REMINDER
    else:
        return
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": context,
        }
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
