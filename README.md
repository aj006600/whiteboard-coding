# 白板題快速上手

> AI 應用工程師面試前的白板題：每章只留最常見、最重要的題目，每題只露出題目，思路和解法摺起來，先自己想再看。

| 章 | 內容 | 優先級 |
|---:|---|---|
| 1 | [印圖形](01-patterns.md) | 【必考】 |
| 2 | [遞推與遞迴](02-recursion.md) | 【必考】 |
| 3 | [數字題](03-numbers.md) | 【常考】 |
| 4 | [字串題](04-strings.md) | 【常考】 |
| 5 | [陣列題](05-arrays.md) | 【常考】 |
| 6 | [二維陣列和矩陣](06-matrix.md) | 【常考】 |
| 7 | [搜尋與排序](07-search-sort.md) | 【常考】 |
| 8 | [Linked list](08-linked-list.md) | 【常考】 |
| 9 | [Stack 和 Queue](09-stack-queue.md) | 【常考】 |
| 10 | [滑動視窗](10-sliding-window.md) | 【常考】 |
| 11 | [加分題](11-bonus.md) | 【加分】 |

每一題先看題目，自己在紙上用小例子推一次，再點開「思路」和「解法」對答案；解法標題後面的括號是時間和空間複雜度。每章裡的題目照【必考】、【常考】、【加分】排。面試前看 [cheatsheet.md](cheatsheet.md)。

## 驗證

講義裡的程式和 [`solutions/`](solutions/) 一字不差，所有輸出都是 **Python 3.13.7** 實際執行的結果，由 [`scripts/verify.py`](scripts/verify.py) 產生和檢查：

```bash
uv run --python 3.13 --no-project scripts/verify.py           # 檢查全部
uv run --python 3.13 --no-project scripts/verify.py --update  # 用實際執行結果改寫輸出
```

verify 會跑講義裡的每個程式區塊和 [`tests/`](tests/) 裡每一題的邊界測試，也會檢查每題的版面（題目後面只有「思路」「解法」「變化題」三個摺疊，「解法」和「變化題」裡只有程式和輸出），以及每個連結都找得到。
