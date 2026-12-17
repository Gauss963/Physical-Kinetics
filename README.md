# Physical Kinetics

E. M. Lifshitz 與 L. P. Pitaevskii，《Course of Theoretical Physics》第十卷。英文重排本採 A4 雙面版心，正文、公式及索引皆可搜尋。原稿為同目錄的 `Physical-Kinetics.pdf`。

## 閱讀與核對

- 開啟 [重排本](main.pdf)，可從目錄或 PDF 書籤跳到章節。索引保留原版頁碼，點擊數字會跳到該原頁文字在新版的起點。長段落重排後可能跨頁。
- 開啟 [逐頁對照](compare.html)，左欄是原稿，右欄是相應的新頁。可用左右方向鍵、章節選單、原稿頁序、圖號與縮放。例：輸入 444 可對照原書印刷頁 435 的圖 34。檢視器可離線使用，搬移時請連同 `proof/` 一起複製。
- [校對紀錄](PROOFREADING.md) 說明原稿的疑點與判讀。另可直接查閱 [逐頁對應](proof/pages.tsv)、[章節統計](proof/chapters.tsv)、[式號定位](proof/equations.tsv) 和 [插圖定位](proof/figures.tsv)。表中的 new 欄使用 PDF 實體頁序，從封面算起。
- 插圖總覽分為 [圖 1 至 20](proof/plate1.png) 與 [圖 21 至 35](proof/plate21.png)。

## 編譯

在本目錄執行以下指令。首次執行時 Tectonic 可能需要下載套件及字型。

```sh
tectonic --keep-logs main.tex
```

只編譯指定章節時，可用 Python 3 執行下列指令，章號可填 1 至 12。輸出在 `build/part-9.pdf`，保留全書章、節與圖號，頁碼從 1 起算。

```sh
python3 tools/chapter.py 9
```

[原始碼壓縮檔](physical-kinetics-latex.zip) 包含編譯所需的 TeX 檔、分章工具、說明及 TSV 紀錄。原始掃描、編譯產物和逐頁對照圖另存於工作目錄。重編不依賴掃描、封面 PDF 或 `tmp/`。

## 編輯

- `main.tex` 管理字型、版面、章節與記號。首張用 `\include{cover}` 直接繪製 TikZ 封面，背面留白。原始設計保留在 `cover/`。
- `publication.tex` 收錄扉頁、出版服務資訊、叢書書目和版權資料。目錄自動產生，序言與記號表在 `preface.tex`、`notation.tex`。
- `chapter1.tex` 至 `chapter12.tex` 依原書分章。搜尋 `% Source PDF 444` 可找到該掃描頁的起點。請保留 `\origpage` 以維持 `index.tex` 的跳轉。
- `figures/figNNN.tex` 為 35 幅編號圖，`figures/eq*.tex` 為 14 個圖解公式，`figures/imprint.tex` 為出版標記。每圖獨立，以 `\input` 引用。共用線型與配色見 `diagram-styles.tex` 和主檔。
- 逐頁對照圖與 TSV 對應本次交付版本，日後修改正文或調整頁面時需重新產生。
