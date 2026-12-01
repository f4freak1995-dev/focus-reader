# Align Reader 行间 · Sources and licenses / 来源与许可

This page accompanies the browser reader, its downloadable dictionaries and reading-time data. 网页版随附的词库、阅读时长数据、字体与软件组件各自保留以下署名和许可。[Original application terms / 应用原创部分](LICENSE.txt)

## Dictionaries and reading data / 辞典与阅读数据

- 中華民國教育部（Ministry of Education, R.O.C.）。[《重編國語辭典修訂本》](https://dict.revised.moe.edu.tw/)（版本編號：2015_20260929）；[《成語典》](https://dict.idioms.moe.edu.tw/)（版本編號：2020_20260929）。[CC BY-ND 3.0 Taiwan](https://creativecommons.org/licenses/by-nd/3.0/tw/)。查词分片按来源保留原词目、汉语拼音与释义，完整使用说明见[修订本 PDF](moe-revised-usage.pdf)及[成语典 PDF](moe-idioms-usage.pdf)。[Official distribution / 教育部公眾授權網](https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html)
- CC-CEDICT editors and contributors. Dictionary entries, pronunciation, English glosses, simplified/traditional lookup forms and extracted technical and domain indexes are distributed under [CC BY-SA 4.0](english-licenses/CC-BY-SA-4.0.txt). 简繁词形用于查询，领域与科学术语索引保留相同署名和许可。[CC-CEDICT](https://cc-cedict.org/) · [Source records / 来源版本](sources-manifest.json)
- Zhang et al. (2022), *The database of eye-movement measures on words in Chinese reading*. The timing data use gaze durations as a starting point; the reader also uses length-based fallback estimates. 候选毫秒数包含工程估算，不能当作每个词的实测阅读时间。[Paper](https://doi.org/10.1038/s41597-022-01464-6) · [Dataset](https://osf.io/94wue/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Jieba, fxsjy and contributors, [MIT](jieba-license.txt). THUOCL, THUNLP, Tsinghua University, [MIT](THUOCL-license.txt). Selected word forms, idioms and domain terms support segmentation. 使用来源词形与词频构建分词索引。THUOCL research citation: Shiyi Han, Yuhui Zhang, Yunshan Ma, Cunchao Tu, Zhipeng Guo, Zhiyuan Liu, Maosong Sun (2016), *THUOCL: Tsinghua Open Chinese Lexicon*. [Segmentation sources](lexicon-expansion-manifest.json) · [Domain sources](domain-corpus-manifest.json)
- Wikidata contributors, selected labels, aliases and descriptions under [CC0 1.0](https://www.wikidata.org/wiki/Wikidata:Licensing). Unicode, Inc., Unihan 17.0.0, character-level Mandarin reading candidates under [Unicode License V3](unicode-license.txt). 拼音单字候选与整词读音分别处理。[Unihan source](pinyin-sources-manifest.json)
- Open English Wordnet team and Princeton University WordNet. English headwords, senses, parts of speech and word forms derive from Open English WordNet 2025+ under [CC BY 4.0](english-licenses/EWN-LICENSE.md) with the [Princeton WordNet license](english-licenses/WNDB-LICENSE.txt). Carnegie Mellon University, pronunciation and syllable candidates from the [CMU Pronouncing Dictionary](english-licenses/CMUDICT-LICENSE.txt).
- Robyn Speer, **wordfreq 3.1.1**. Public word-frequency estimates are converted to reader features. The data are licensed under [CC BY-SA 4.0](english-licenses/CC-BY-SA-4.0.txt). Upstream sources include SUBTLEX by Marc Brysbaert and colleagues; full credits, conditions and research citations are included in the [wordfreq attribution notice](english-licenses/WORDFREQ-NOTICE.md), [README](english-licenses/WORDFREQ-README.md) and [software license](english-licenses/WORDFREQ-LICENSE.txt). [Academic citation](https://doi.org/10.5281/zenodo.7199437)
- The combined English adaptive data and derived timing candidates are distributed under [CC BY-SA 4.0](english-licenses/CC-BY-SA-4.0.txt). Changes include normalizing lookup keys, selecting a candidate pronunciation, converting frequency bins and exporting definitions and timing features as JSON shards. 英语自适应数据及衍生时长候选沿用上述数据许可。个人阅读状态另存于用户自己的书库。[Versions, upstream URLs and hashes / 来源与校验值](english-sources-manifest.json)

## Reading fonts / 阅读字体

The nine font binaries in six families use upstream files in their original formats. 六种内置字体保留原作者的 [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/) 与版权声明。逐项版本、来源和校验值见[字体清单](font-licenses/manifest.json)。

- [Noto Serif CJK SC](font-licenses/noto-serif-OFL.txt) · [Noto Sans CJK SC](font-licenses/noto-sans-OFL.txt)
- [LXGW WenKai Lite](font-licenses/wenkai-OFL.txt) · [Source Serif 4](font-licenses/source-serif-OFL.txt)
- [Literata](font-licenses/literata-OFL.txt) · [Atkinson Hyperlegible Next](font-licenses/atkinson-OFL.txt)

## PDF and software / PDF 与程序组件

[Software dependency notices / 软件依赖许可](dependency-licenses.txt) include React, JSZip, DOMPurify, Marked, Lucide and PDF.js. PDF.js is distributed under [Apache License 2.0](pdfjs/LICENSE.txt). Its supporting resources retain separate notices:

- [Adobe CMaps](pdfjs/cmaps/LICENSE) · [Foxit standard fonts](pdfjs/standard_fonts/LICENSE_FOXIT) · [Liberation fonts](pdfjs/standard_fonts/LICENSE_LIBERATION)
- [JBIG2](pdfjs/wasm/LICENSE_JBIG2) · [PDF.js JBIG2](pdfjs/wasm/LICENSE_PDFJS_JBIG2) · [OpenJPEG](pdfjs/wasm/LICENSE_OPENJPEG) · [PDF.js OpenJPEG](pdfjs/wasm/LICENSE_PDFJS_OPENJPEG)
- [qcms](pdfjs/wasm/LICENSE_QCMS) · [PDF.js qcms](pdfjs/wasm/LICENSE_PDFJS_QCMS) · [QuickJS](pdfjs/wasm/LICENSE_QUICKJS.txt) · [Mozilla PDF.js QuickJS](pdfjs/wasm/LICENSE_PDFJS_QUICKJS.txt)
