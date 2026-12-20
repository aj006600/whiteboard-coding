# 白板題快速上手

> **讀題 → 複述並確認邊界 → 小數字手算 → 找規律 → 先講做法再寫 → 拿例子逐行走一遍 → 講複雜度和改進**

AI 應用工程師技術面試的白板題。面試方式是邊講思路邊寫、主管會追問、每題打分；已知考過「爬樓梯」和「印出三角形」，所以範圍是**入門級**：基本迴圈、條件判斷、字串和陣列的操作，重點在能不能把思路講清楚，不是演算法競賽題。

每一題都有四樣東西：

| 在哪裡 | 是什麼 |
|---|---|
| 各章的 Markdown | 講義：每題直接看到題目和解法（程式和輸出），其他細節摺起來 |
| [`solutions/`](solutions/) | 參考解答，一題一個檔；講義裡的程式和這裡**一字不差** |
| [`practice/`](practice/) | 空白練習檔：只有題目說明和函式簽名，讓你自己寫 |
| [`tests/`](tests/) | 測試，同一份可以測 `practice/` 也可以測 `solutions/` |

講義裡的輸出、呼叫樹和表格，**全部是實際執行產生的**，由 [`scripts/verify.py`](scripts/verify.py) 檢查。只用 Python 標準函式庫。

## 怎麼使用

| 階段 | 做法 |
|---|---|
| **學習** | 開始之前先看一次[小抄第 3 節](cheatsheet.md#3-常用手法與適用題型)，知道有哪幾招；再依[學習順序](#學習順序)讀章節。每一題先看題目，**自己在紙上用小例子推一次再看解法**；卡住就展開「規律與做法」 |
| **練習** | 打開 `practice/` 的檔案自己寫，用 `scripts/check.py` 驗證（見[下一節](#用-practice-和-tests-自我練習)） |
| **練口說** | 用[小抄第 1 節](cheatsheet.md#1-答題六步驟每一題都走)每一步的開口第一句，對著題目從讀題講到複雜度，出聲講一次 |
| **模擬面試** | [mock-interview.md](mock-interview.md) 27 題，分三組難度，計時、出聲，照評分表打分 |
| **複習狀況** | [my-mistakes.md](my-mistakes.md)：卡住、看錯題目、寫完有 bug 等狀況各一頁（目前是示範，之後換成你自己的紀錄） |
| **面試前 10 分鐘** | 看 [cheatsheet.md](cheatsheet.md) |

## 用 practice 和 tests 自我練習

1. 打開 `practice/` 裡的題目檔，例如 [`practice/ch01_02_pyramid.py`](practice/ch01_02_pyramid.py)。檔案裡只有題目說明和函式簽名，每個函式的 docstring 寫了這個函式要用哪種寫法（例如「解法一：巢狀迴圈」）。
2. 直接在函式裡寫（docstring 留著沒關係）。**先在紙上寫，再打進檔案**，最接近面試現場。
3. 跑這一題的測試：

```bash
python3 scripts/check.py ch01_02
```

| 指令 | 作用 |
|---|---|
| `python3 scripts/check.py ch01_02` | 測一題（題號就是檔名的前段 `chNN_MM`） |
| `python3 scripts/check.py ch01` | 測整章 |
| `python3 scripts/check.py` | 測全部 |
| `python3 scripts/check.py --solutions ch01_02` | 改測參考解答（確認測試本身沒問題） |
| `git checkout -- practice/ch01_02_pyramid.py` | 把練習檔還原成空白，重新練 |

- 一題通常有好幾個函式（直覺解、改進版、用內建、不用內建），測試**每個都會測**。只寫了其中一個時，其他的會顯示沒通過；最後一行會列出還沒通過的函式和案例數。
- 印圖形的題目比對**完整輸出**，連行尾空格和換行都要一樣。沒通過時會把預期和實際並排印出，`·` 是空格、`↵` 是換行，多一個空格也看得出來。
- 測試涵蓋一般情況和邊界情況（0、1、空字串、空 list、負數、重複值……）。
- `check.py` 不用安裝任何東西，Python 3.10 以上都能跑。

## 練習時關掉自動補全和 AI 輔助

面試當天可能是手寫，也可能是沒有補全的共用編輯器。平常靠補全和 AI 寫出來的程式，會讓你**以為自己會**；現場少了它們，冒號、括號、`range` 的邊界都要自己來。練習時請關掉：

| 工具 | 怎麼關 |
|---|---|
| **最接近現場** | 用紙筆或白板寫，寫完再打進 `practice/` 的檔案跑 `check.py` |
| VS Code | 在這個專案的 `.vscode/settings.json`（或使用者設定）加上 `"editor.quickSuggestions": false`、`"editor.suggestOnTriggerCharacters": false`、`"editor.inlineSuggest.enabled": false`；有裝 GitHub Copilot 的話加 `"github.copilot.enable": {"*": false}`、`"github.copilot.nextEditSuggestions.enabled": false`，或在 Extensions 對 AI 擴充選「Disable (Workspace)」 |
| JetBrains（PyCharm） | Settings → Editor → General → Code Completion 關掉自動彈出；停用 AI Assistant 和其他 AI 補全外掛 |
| Cursor 等內建 AI 的編輯器 | 練習時改用純文字編輯器（例如系統內建的文字編輯程式），或用紙筆 |

另外，練習時**不要一直按執行來試**。先自己用變數表走一遍（每個變數一欄，每跑一行就把改變的值記下來），確定了再跑測試。

## Python 版本

講義的輸出是 **Python 3.13.7** 的執行結果。程式和測試只用標準函式庫，**Python 3.10 以上都能跑，測試全部通過**。不同版本的差別只在少數錯誤訊息的用字（用 `verify.py --python` 實際跑各版本比對）：

| 版本 | 和講義的差別 |
|---|---|
| 3.13、3.12 | 完全相同 |
| 3.11 | 少數錯誤訊息用字不同，例如 `RecursionError` 有時多了 `in comparison`、`max()` 遇到空序列是 `max() arg is an empty sequence` |
| 3.10 | 同 3.11，另外還有幾個 `RecursionError` 和 `ZeroDivisionError: integer division or modulo by zero` 的用字不同 |

面試時錯誤訊息的逐字內容不重要，**錯誤類型和原因**才是重點。

準備 3.13（擇一）：

```bash
python3 --version                                         # 已經是 3.13 就直接用
uv python install 3.13                                    # 用 uv 安裝
uv run --python 3.13 --no-project scripts/verify.py       # 用 3.13 跑完整驗證
```

## 章節總表

圖例：【必考】一定要會 · 【常考】很常出現 · 【加分】點到為止。狀態欄自己更新：⬜ 未讀 · 🟨 讀過但不熟 · ✅ 熟練

| # | 章節 | 優先級 | 一句話重點 | 狀態 |
|---:|---|---|---|:---:|
| 1 | [印圖形](01-patterns.md) | 【必考】 | 先畫圖列表（第 i 行、空格、符號），公式 = 第 1 行的值 + (i − 1) × 每行變化，最後才寫程式 | ⬜ |
| 2 | [遞推與遞迴](02-recursion.md) | 【必考】 | 想最後一步找遞推式；遞迴 → 記憶化 → 迴圈 → 只留幾個變數，O(2^n) 降到 O(n)；同一套步驟做動態規劃（打家劫舍、零錢兌換、走格子） | ⬜ |
| 3 | [數字題](03-numbers.md) | 【常考】 | `% k == 0` 判斷整除、`% 10` 拿個位、`// 10` 去個位；先問 0、1、負數 | ⬜ |
| 4 | [字串題](04-strings.md) | 【常考】 | 字串不能改，迴圈裡收集用 list + `join`；計數用 dict，頭尾比對用雙指標 | ⬜ |
| 5 | [陣列題](05-arrays.md) | 【常考】 | 初始值用第一個元素不用 0；查有沒有出現過用 set；原地修改和回傳新 list 要先問；股票題走一次記最低價 | ⬜ |
| 6 | [二維陣列和矩陣](06-matrix.md) | 【常考】 | `matrix[r][c]`；開新矩陣用 `[[0] * cols for _ in range(rows)]`；轉 90 度 = 轉置 + 每列反轉；螺旋用四個邊界；矩陣乘法三層迴圈 | ⬜ |
| 7 | [搜尋與排序](07-search-sort.md) | 【常考】 | 二分搜尋三件事一致：`lo <= hi`、`mid + 1`、`mid - 1`；氣泡、選擇、插入排序都是 O(n²)，合併排序一定 O(n log n)；區間題先照起點排序再走一次 | ⬜ |
| 8 | [Linked list](08-linked-list.md) | 【常考】 | 另外用指標從頭走到 `None`；改 `.next` 前先存下一個；頭可能被刪就接 dummy；找中間、有沒有環用快慢指標 | ⬜ |
| 9 | [Stack 和 Queue](09-stack-queue.md) | 【常考】 | stack 後進先出用 list，queue 先進先出用 deque；括號配對、最小值 stack、兩個 stack 做 queue、後綴運算式 | ⬜ |
| 10 | [常用的資料結構手法](10-techniques.md) | 【常考】 | dict 計數、set 判斷出現過、雙指標、滑動視窗；看到什麼題目該想到哪一個 | ⬜ |
| 11 | [加分題](11-bonus.md) | 【加分】 | 樹的走訪、深度和翻轉、BST；排列；heap 前 k 大、LRU cache、網格 DFS/BFS、XOR；拓撲排序、Trie、`n & (n - 1)` 數 1；點到為止 | ⬜ |

| 其他檔案 | 內容 |
|---|---|
| [cheatsheet.md](cheatsheet.md) | 一頁小抄：答題六步驟、印圖形的推導方法、常用手法與適用題型、複雜度速查、每個狀況一句提醒 |
| [mock-interview.md](mock-interview.md) | 模擬題單 27 題，三組難度，每題有建議時間、評分重點、追問與答案、對應的章節 |
| [my-mistakes.md](my-mistakes.md) | 面試狀況的一頁式複習：當時的情況、正確的做法、為什麼會那樣、下次開口前要先做的一件事 |

## 和 blind75 的對照

這份講義是入門級。某一章練熟了想往上練，去 [blind75](https://github.com/aj006600/blind75) 對應的資料夾：

| 這份講義 | blind75 |
|---|---|
| 第 1 章 印圖形、第 3 章 數字題 | 沒有（blind75 沒有這類入門題） |
| 第 2 章 遞推與遞迴 | [12-1d-dp](https://github.com/aj006600/blind75/tree/main/12-1d-dp)、[13-2d-dp](https://github.com/aj006600/blind75/tree/main/13-2d-dp) |
| 第 4 章 字串題 | [01-arrays-hashing](https://github.com/aj006600/blind75/tree/main/01-arrays-hashing)、[02-two-pointers](https://github.com/aj006600/blind75/tree/main/02-two-pointers) |
| 第 5 章 陣列題 | [01-arrays-hashing](https://github.com/aj006600/blind75/tree/main/01-arrays-hashing)、[02-two-pointers](https://github.com/aj006600/blind75/tree/main/02-two-pointers)、[14-greedy](https://github.com/aj006600/blind75/tree/main/14-greedy) |
| 第 6 章 二維陣列和矩陣 | [16-math-geometry](https://github.com/aj006600/blind75/tree/main/16-math-geometry) |
| 第 7 章 搜尋與排序 | [05-binary-search](https://github.com/aj006600/blind75/tree/main/05-binary-search)、[15-intervals](https://github.com/aj006600/blind75/tree/main/15-intervals) |
| 第 8 章 Linked list | [06-linked-list](https://github.com/aj006600/blind75/tree/main/06-linked-list) |
| 第 9 章 Stack 和 Queue | [04-stack](https://github.com/aj006600/blind75/tree/main/04-stack) |
| 第 10 章 常用手法 | [01-arrays-hashing](https://github.com/aj006600/blind75/tree/main/01-arrays-hashing)、[02-two-pointers](https://github.com/aj006600/blind75/tree/main/02-two-pointers)、[03-sliding-window](https://github.com/aj006600/blind75/tree/main/03-sliding-window) |
| 第 11 章 加分題 | [07-trees](https://github.com/aj006600/blind75/tree/main/07-trees)、[08-tries](https://github.com/aj006600/blind75/tree/main/08-tries)、[09-heap](https://github.com/aj006600/blind75/tree/main/09-heap)、[10-backtracking](https://github.com/aj006600/blind75/tree/main/10-backtracking)、[11-graphs](https://github.com/aj006600/blind75/tree/main/11-graphs)、[17-bit-manipulation](https://github.com/aj006600/blind75/tree/main/17-bit-manipulation) |

## 學習順序

### 只有一晚（約 3 小時）

先保住**這場考過的兩種題目**（印三角形、爬樓梯）和**答題流程**。

| 時間 | 讀什麼 |
|---|---|
| 40 分 | [cheatsheet.md](cheatsheet.md) 整頁：第 1 節每一步的開口第一句出聲唸、第 5 節每個狀況一句提醒 |
| 50 分 | [第 1 章](01-patterns.md)：開頭的「推導方法」+ 1.1（含變化題 2 靠右對齊）、1.2、1.3（每題看解法，展開「規律與做法」）；親手寫 `practice/ch01_02_pyramid.py` 跑 `check.py ch01_02` |
| 45 分 | [第 2 章](02-recursion.md) 2.1 爬樓梯全部（呼叫樹、四種寫法），照六步驟出聲講一次；親手寫兩個變數的版本跑 `check.py ch02_01` |
| 30 分 | [mock-interview.md](mock-interview.md) 的 M1、M8、M9：計時、出聲 |
| 15 分 | [my-mistakes.md](my-mistakes.md) 每頁的「下次開口前要先做的一件事」，再看一次 cheatsheet 第 5 節 |

### 三天

| 天 | 讀什麼 |
|---|---|
| 第 1 天 | [小抄](cheatsheet.md#1-答題六步驟每一題都走)第 1、5 節 + 第 1 章全部（【必考】）：每一題先自己畫表推公式，再對照；practice 至少寫 1.1、1.2、1.3、1.4（變化題也要寫） |
| 第 2 天 | 第 2 章 2.1–2.7（【必考】）：每題照六步驟出聲講一次；practice 寫 2.1、2.2、2.6；再看 2.8–2.10 動態規劃的解法。再看第 3、4 章每題的解法和「常見錯誤」 |
| 第 3 天 | 第 5、7 章每題的解法和「常見錯誤」；第 6 章 6.1、6.2；第 8 章 8.1、8.2、8.4、8.5（linked list，先畫箭頭圖再寫）；第 9 章 9.1、9.2；[mock-interview.md](mock-interview.md) A、B 組各抽兩題計時做；[my-mistakes.md](my-mistakes.md)；最後看 cheatsheet |

### 一週

| 天 | 讀什麼 |
|---|---|
| 第 1 天 | [小抄](cheatsheet.md#1-答題六步驟每一題都走)第 1、5 節：六步驟的開口第一句唸熟；第 1 章 1.1–1.3 和它們的變化題，每題 practice 兩種寫法都寫 |
| 第 2 天 | 第 1 章 1.4–1.7、第 2 章 2.1–2.3 |
| 第 3 天 | 第 2 章 2.4–2.11（後四題是動態規劃）、第 3 章 |
| 第 4 天 | 第 4、5 章：特別注意「用內建 / 不用內建」兩個版本都要會；[mock-interview.md](mock-interview.md) A 組全部 |
| 第 5 天 | 第 6、7 章 |
| 第 6 天 | 第 8、9 章（linked list 每題先畫箭頭圖再寫） |
| 第 7 天 | 第 10 章（手法總整理），第 11 章看過就好；mock B、C 組計時、錄音、照評分表打分；重做狀態是 🟨 的題目；[my-mistakes.md](my-mistakes.md)；cheatsheet |

## 每一題的結構

| 部分 | 內容 |
|---|---|
| 題目 | 題目敘述與輸入輸出範例 |
| 解法 | 只有程式和實際印出的結果：先最直覺的解法，再改進版；會被要求不用內建的題目，兩個版本都有 |
| ▶ 容易看錯的地方 | 題目裡容易讀錯的細節（有的題目才有） |
| ▶ 該反問的邊界 | 該問面試官的問題、為什麼要問、沒得問時的假設 |
| ▶ 規律與做法 | 規律是什麼、為什麼；解法裡每段程式的說明和遞迴的呼叫樹也在這裡 |
| ▶ 複雜度 | 時間、空間，以及一句話怎麼講 |
| ▶ 常見錯誤 | 錯的版本和它實際跑出來的錯誤結果 |
| ▶ 追問與變化題 | 面試官可能的追問和答案 |

▶ 的部分都摺在 `<details>` 裡，點開才看得到。

講義裡沒有逐題附上手算和逐行追蹤：練習時請自己在紙上做，用小數字手算找規律、寫完用變數表走一遍。

**講義裡的程式怎麼跑**：每題開頭有一個看不見的標記 `<!-- solution: 檔名 -->`，那一題裡的程式區塊可以直接使用 `solutions/` 那個檔案的函式。所以 `print(climb_two_vars(5))` 在講義裡可以直接跑；自己複製到別處跑的話，要先 `from solutions.ch02_01_climb_stairs import *`。

## 驗證：verify.py

```bash
uv run --python 3.13 --no-project scripts/verify.py                    # 全部檢查
uv run --python 3.13 --no-project scripts/verify.py 01-patterns.md     # 只檢查一個檔案
uv run --python 3.13 --no-project scripts/verify.py --update           # 用實際執行結果重寫輸出和表格
uv run --python 3.13 --no-project scripts/verify.py --python python3.10  # 用別的版本跑，看差在哪
```

一個指令檢查這些事，全部通過才會印出 `All checks passed.`：

1. 每個 `solutions/` 的檔案都有對應的 `practice/`（函式名稱和參數一樣）和 `tests/`。
2. 所有測試對 `solutions/` 都通過。
3. 講義裡每個 ` ```python ` 區塊都在獨立的程序裡執行；如果區塊裡定義的函式和 `solutions/` 裡的同名，**內容必須一字不差**；`solutions/` 裡的每個函式都必須出現在講義裡。
4. `<!-- output -->` 區塊和實際輸出一字不差。預期會出錯的區塊標 `<!-- verify: error 錯誤類型 -->`，輸出只顯示最後一行錯誤訊息；無窮迴圈的示範標 `<!-- verify: skip 原因 -->` 不執行。
5. `<!-- gen: ... -->` 和 `<!-- /gen -->` 之間的呼叫樹、印出結果和表格，和 [`scripts/docgen.py`](scripts/docgen.py) 實際產生的一字不差。
6. 每一段都用兩個不同的 `PYTHONHASHSEED` 各跑一次，輸出不同就失敗（避免把 set 的順序寫進講義）。
7. 連到其他檔案和標題（`#錨點`）的連結都存在。
8. 題目格式：每題有優先級標籤，「題目」「解法」和五個摺疊齊全、順序正確；「解法」裡只有程式和輸出。

## 目錄結構

```text
.
├── README.md                 # 導覽、練習方法、學習順序、版本、驗證
├── 01-patterns.md            # 第 1–11 章：題目
├── 02-recursion.md
├── 03-numbers.md
├── 04-strings.md
├── 05-arrays.md
├── 06-matrix.md
├── 07-search-sort.md
├── 08-linked-list.md
├── 09-stack-queue.md
├── 10-techniques.md
├── 11-bonus.md
├── cheatsheet.md             # 一頁小抄
├── mock-interview.md         # 模擬題單 27 題
├── my-mistakes.md            # 面試狀況一頁式複習
├── solutions/chNN_MM_*.py    # 參考解答，一題一個檔
├── practice/chNN_MM_*.py     # 空白練習檔
├── tests/test_chNN_MM_*.py   # 測試（tests/support.py 決定測 solutions 還是 practice）
└── scripts/
    ├── check.py              # 練習用：對 practice/ 跑某一題的測試
    ├── verify.py             # 全部檢查
    └── docgen.py             # 產生講義裡的呼叫樹、印出結果和表格
```
