# このリポジトリについて

研究者・大西洋（北海道教育大学岩見沢校／視覚伝達デザイン）の研究支援用の設定を置いている。

- `research/profile.md`：研究紹介、研究の軸（制作を翻訳として捉える立場）、用語の使い分け、参照文献
- `.claude/agents/research-compass.md`：研究の軸の番人（`/jiku` で呼び出す）
- `.claude/agents/aesthetics-scholar.md`：美学研究の第一人者のペルソナ（`/bigaku` で呼び出す）
- `.claude/agents/bibliography-checker.md`：文献の確認係。実在・書誌・使い方を確かめる（`/bunken`）
- `.claude/agents/methods-reviewer.md`：方法論の点検者。データと主張の釣り合いを見る（`/houhou`）
- `.claude/agents/design-practitioner.md`：デザイン実践者。制作と教育の現場の目で読む（`/jissen`）
- `.claude/agents/grant-reviewer.md`：審査員。論文は査読者、申請書は審査委員の目で読む（`/shinsa`）
- `.claude/skills/zenin/`：上の6人に同じ草稿を同時に読ませ、指摘を一つにまとめる（`/zenin`）

## 研究上の文章を扱うときの原則

論文・申請書・研究設計・授業計画などを書いたり直したりするときは、依頼が明示されていなくても `research/profile.md` の軸と用語の使い分けに沿って書く。軸からのずれ、データに比べた言い過ぎ、未確認の文献に気づいたら、作業の最後に一言添える。

## 自動点検（フック）

`.claude/settings.json` の UserPromptSubmit フック（`.claude/hooks/jiku-reminder.py`）が、メッセージに「論文」「申請」「調書」「草稿」「研究計画」などの言葉を含むとき、research-compass の基準で点検するよう指示を差し込む。キーワードはスクリプト内の `KEYWORDS` で増減できる。

さらに、メッセージが論文などの文書（`PANEL_DOCS`：論文・草稿・原稿・紀要・投稿・研究書・申請書・調書）と、点検を頼む語（`PANEL_ACTIONS`：確かめる・確認・点検・チェック・見て・読んで・査読など）の両方を含むときは、6人の点検パネル（`/zenin`）を自動で起動するよう指示する。メッセージに「パネルなし」または「単独で」と書くと、パネルは起動しない。
