# 練習題：Git 與 CI/CD

請依序完成每一題。每題都會寫出「目標」「步驟」和「完成標準」。卡住時再展開「提示／解答」。

---

## 練習 0：準備環境

你可以從下面兩種方式選一種。

**方式 A：GitHub Codespaces（推薦，只需要瀏覽器）**

1. 在倉庫首頁按綠色的 **Code** 按鈕，切到 **Codespaces** 分頁，再按 **Create codespace on main**。
2. 等待雲端版 VS Code 開啟，下方就有終端機（Terminal）可以使用。
3. 在終端機執行：
   ```bash
   pip install -r requirements-dev.txt
   pytest -v
   ```

**方式 B：自己的電腦**

```bash
git clone https://github.com/musicjazz5/git-cicd-practice.git
cd git-cicd-practice
git config user.name "你的名字"
git config user.email "你的 email"
pip install -r requirements-dev.txt
pytest -v
```

**完成標準**：看到 `5 passed`。

---

## 練習 1：第一個 Pull Request（GitHub Flow）

**目標**：走完一次「開分支 → commit → push → PR → CI → 合併」的完整流程。

**步驟**

```bash
git switch -c docs/my-name          # 建立並切換到新分支
# 編輯 README.md，把「練習者：」那一行改成你的名字
git status                          # 確認哪些檔案被修改
git diff                            # 看看改了什麼
git add README.md
git commit -m "docs: 新增練習者名字"
git push -u origin docs/my-name
```

接著到 GitHub 頁面開 Pull Request，在描述欄寫 `Closes #1`。觀察 PR 底下 CI 的執行過程（lint → test × 3），全部變綠色後按 **Merge**。

最後回到本機同步：

```bash
git switch main
git pull
git log --oneline --graph
```

**完成標準**：PR 已合併，Issue #1 自動關閉，Actions 頁面的 `deploy` job 有執行。

---

## 練習 2：故意讓 CI 失敗

**目標**：了解 CI 如何擋下有問題的程式碼，以及怎麼看錯誤紀錄。

**步驟**

1. 開新分支 `chore/break-ci`。
2. 在 `src/calculator.py` 最上面加一行沒有用到的 `import os`。
3. commit、push，然後開 PR。
4. 觀察 CI 出現紅色的 X。點進 **Details** 找到錯誤訊息（應該是 `F401 'os' imported but unused`）。
5. 注意 `test` job 被跳過了，因為它設定了 `needs: lint`。
6. 刪掉那一行再 commit、push。同一個 PR 的 CI 會自動重新執行並變綠。
7. 合併 PR，PR 描述寫 `Closes #2`。

**完成標準**：你能說出 CI 失敗的原因，以及 `needs` 的作用。

<details><summary>提示</summary>

本機可以先執行 `ruff check .`，push 前就能發現錯誤。`ruff check . --fix` 可以自動修正部分問題。
</details>

---

## 練習 3：先寫測試，再修 Bug（TDD）

**目標**：體驗「先寫會失敗的測試 → 修程式 → 測試通過」。

現在 `divide(10, 0)` 會拋出 Python 內建的 `ZeroDivisionError`。需求是改成拋出 `ValueError("不能除以 0")`。

**步驟**

1. 開分支 `fix/divide-by-zero`。
2. 先在 `tests/test_calculator.py` 加入測試：
   ```python
   import pytest

   def test_divide_by_zero():
       with pytest.raises(ValueError, match="不能除以 0"):
           divide(10, 0)
   ```
3. 先只 commit 測試並 push，然後開 PR，確認 CI **失敗**。這代表測試有效，能抓到 bug。
4. 修改 `divide` 函式，讓測試通過，再 commit、push，確認 CI 變綠。
5. 合併 PR，PR 描述寫 `Closes #3`。

<details><summary>解答</summary>

```python
def divide(a, b):
    if b == 0:
        raise ValueError("不能除以 0")
    return a / b
```

另外，`import pytest` 要放在檔案最上方。ruff 的 `I` 規則會檢查 import 的排序。
</details>

---

## 練習 4：解決合併衝突

**目標**：學會處理真實團隊最常遇到的情況：兩個人改到同一行。

倉庫裡已經預先準備了兩個分支：

- `practice/greeting-a`：把問候語改成 `Hi, {name}!`
- `practice/greeting-b`：把問候語改成 `你好，{name}！`

**步驟**

1. 在 GitHub 上為 `practice/greeting-a` 開 PR 並合併。
2. 再為 `practice/greeting-b` 開 PR，GitHub 會顯示 **This branch has conflicts**。
3. 在本機解決衝突：
   ```bash
   git fetch origin
   git switch practice/greeting-b
   git merge origin/main          # 這時會出現 CONFLICT
   git status                     # 查看哪些檔案有衝突
   ```
4. 打開 `src/calculator.py`，你會看到：
   ```
   <<<<<<< HEAD
       return f"你好，{name}！"
   =======
       return f"Hi, {name}!"
   >>>>>>> origin/main
   ```
   決定要保留哪個版本，或兩個合併成新寫法，然後刪除 `<<<<<<<`、`=======`、`>>>>>>>` 三行標記。
5. `tests/test_calculator.py` 的 `test_greet` 也會出現衝突。**測試裡的期望值要和你選擇的程式碼一致**，否則 CI 會失敗。
6. 執行 `pytest` 確認通過，然後：
   ```bash
   git add .
   git commit                     # 使用預設的合併訊息即可
   git push
   ```
7. PR 的衝突消失、CI 變綠後就可以合併。PR 描述寫 `Closes #4`。

**加分題**：用 `git rebase origin/main` 代替 merge 再做一次（需要另外建立兩個衝突分支）。比較 `git log --graph` 的差異。rebase 後要用 `git push --force-with-lease` 推送。

---

## 練習 5：分支保護

**目標**：讓 `main` 只能透過「CI 通過」的 PR 修改，這是企業的標準做法。

**步驟**

1. 到倉庫的 **Settings → Branches → Add branch ruleset**（或 Add classic branch protection rule），目標設為 `main`。
2. 勾選：
   - **Require a pull request before merging**
   - **Require status checks to pass**，加入 `lint` 和 `test (3.12)` 等檢查項目
3. 回到本機，直接在 `main` 上 commit 後執行 `git push`，觀察推送被拒絕。
4. 用 `git reset --soft HEAD~1` 撤回這個 commit（變更會保留），改用新分支 → PR 的方式提交。

> 注意：免費帳號的「私人」倉庫可能無法使用分支保護。如果看到需要升級的提示，可以到 Settings 最下方把倉庫暫時改成 Public 再練習。這個倉庫裡沒有機密資料。

**完成標準**：直接 push 到 `main` 會被拒絕。Issue #5 寫 `Closes #5`。

---

## 練習 6：自己寫一條發布（Release）流程

**目標**：自己撰寫 workflow。推送版本標籤（tag）時，自動測試、打包並建立 GitHub Release。

**需求**

- 新增 `.github/workflows/release.yml`
- 觸發條件：推送符合 `v*` 格式的 tag
- 步驟：checkout → 安裝 Python → 執行測試 → 把 `src/` 打包成 `calculator.zip` → 建立 Release 並附上 zip

先試著自己寫，寫完之後：

```bash
git switch main && git pull
git tag v1.0.0
git push origin v1.0.0
```

到 **Actions** 和 **Releases** 頁面確認結果。

<details><summary>解答</summary>

```yaml
name: Release

on:
  push:
    tags: ["v*"]

permissions:
  contents: write   # 建立 Release 需要寫入權限

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements-dev.txt
      - run: pytest -v
      - run: zip -r calculator.zip src
      - name: 建立 GitHub Release
        env:
          GH_TOKEN: ${{ github.token }}
        run: gh release create "${{ github.ref_name }}" calculator.zip --generate-notes
```
</details>

**完成標準**：Releases 頁面出現 `v1.0.0`，並附有 `calculator.zip`。Issue #6 寫 `Closes #6`。

---

## 練習 7：救援指令

**目標**：熟悉出錯時的補救方法。每一項都在一個新分支上練習。

| 情境 | 指令 |
|---|---|
| 改到一半，要先切去別的分支 | `git stash` → 切換分支處理事情 → 切回來後 `git stash pop` |
| commit 訊息打錯了（還沒 push） | `git commit --amend -m "新訊息"` |
| 已經 push 的 commit 要撤銷 | `git revert <commit-hash>`（安全，會產生新 commit） |
| 最近 3 個 commit 想整理成 1 個 | `git rebase -i HEAD~3`，把後兩個改成 `squash` |
| 不小心 `reset --hard`，以為東西不見了 | `git reflog` 找到原本的 hash，再 `git reset --hard <hash>` |
| 想找出是哪個 commit 引入 bug | `git bisect start` / `git bisect bad` / `git bisect good <hash>` |

**完成標準**：每個指令至少實際執行過一次。Issue #7 寫 `Closes #7`。

---

## 全部完成之後

你已經有可以寫進履歷的實際經驗：

- 使用 GitHub Flow 透過 Pull Request 協作，並處理過合併衝突。
- 以 GitHub Actions 建立 CI pipeline（lint、多版本 matrix 測試、job 相依性），以及用 tag 觸發的自動 Release 流程。
- 設定分支保護，確保 `main` 只接受通過 CI 的變更。
