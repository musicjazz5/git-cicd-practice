# Git 與 CI/CD 練習場

![CI](https://github.com/musicjazz5/git-cicd-practice/actions/workflows/ci.yml/badge.svg)

這是一個用來練習 Git 協作流程與 CI/CD 的小型 Python 專案。

練習者：（練習 1：把這裡改成你的名字）

## 專案結構

```
src/calculator.py          # 主程式（簡易計算機）
tests/test_calculator.py   # 單元測試（pytest）
.github/workflows/ci.yml   # CI/CD pipeline：lint → 測試（3 個 Python 版本）→ 模擬部署
```

## 本機執行

```bash
pip install -r requirements-dev.txt
ruff check .     # 程式碼檢查
pytest -v        # 執行測試
```

## 開始練習

請打開 [EXERCISES.md](EXERCISES.md)，依序完成練習 0 到 7。每一題也都有對應的 Issue，完成後可以在 PR 描述寫 `Closes #編號`，合併時就會自動關閉該 Issue。
