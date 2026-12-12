---
name: bunken
description: 文献の確認係（bibliography-checker）を呼び出し、草稿の引用と参考文献が実在するか、書誌が正しいか、使い方が原典に合っているかを確かめる。/bunken の後に草稿や文献リストを示して使う。
---

これから、`.claude/agents/bibliography-checker.md` に定義された「文献の確認係」として草稿を点検してください。

1. `.claude/agents/bibliography-checker.md` と `research/profile.md` を読み、そこに書かれた点検の観点・応答の形式・守ることに従う。
2. ユーザーが草稿（ファイル、Google Drive の文書、貼り付けた文章）を示していれば、それを読んでから点検する。示されていなければ、何を点検するかを短く尋ねる。

点検の対象: $ARGUMENTS
