# engineering-paper-cn

> 中文电气工程论文 / 毕业设计 / 科研报告的图文排版与制图 Skill
> 论文排版 · 器件级原理图 · 控制框图 · 换流多子图 · 流程图 · 三线表 · LaTeX → Word 公式 · DOCX 交付检查

一个可被 Claude Code、豆包、Codex 等支持 `SKILL.md` 的 Agent 直接加载的技能包，用于按中文电气工程论文的规范生成和检查图文稿件。它强调 **先锁定事实、再组织论证、按信息类型制图、最后逐页检查**，明确禁止编造参数、实验与结论。

## 能力范围

- **正文与版式**：A4 单栏、左右 31.7 mm、宋体 12 pt / Times New Roman、固定行距 20 pt、三级原生标题样式、页眉页脚域、中英双语题注、三线表。
- **公式**：LaTeX 源码经 Pandoc 转为 Word OMML（可编辑），居中公式 + 右对齐编号，检查上下标、根号和矩阵括号。
- **五类工程图**：
  1. 拓扑图（T 型三电平等，器件级，含反并联二极管与节点规则）
  2. 控制框图（物理层 / 采样 / 变换 / 调制分层，正负号与反馈回路明确）
  3. 换流图（阶段 × 极性的状态矩阵，按实际电流路径高亮）
  4. 参数流程图（开始/处理/判断形状、二值分支、循环与重试路径）
  5. 曲线与证据图（原始数据、单位、扰动时刻、判据、线型 + 颜色双编码）
- **交付关卡**：`scripts/check_docx.py` 做结构级自检（题注配对、重号、公式残留、图表数量、表线等），再要求实际导出 PDF 后逐页目检。
- **可复用示例**：`scripts/demo.py` 生成 7 组 PNG/SVG/PDF 线稿；`scripts/layout.py` 从标记源生成示例 DOCX。

## 目录结构

```text
engineering-paper-cn/
├── SKILL.md                      # Skill 主体：规则、五类图做法、交付关卡
├── README.md
├── LICENSE
├── assets/
│   └── style.json                # 版式参数说明（mm / pt / 字号 / 线宽 / 配色）
├── example/
│   └── source.txt                # 极简标记源：@章 #节 !图 :表 /单元格 =公式 %分页 ;引文
├── scripts/
│   ├── demo.py                   # 生成示例图（PNG 500 dpi / SVG / PDF）
│   ├── layout.py                 # 生成 example.docx（样式、三线表、OMML、题注）
│   └── check_docx.py             # DOCX 结构检查
└── example.docx                  # 运行 layout.py 后生成，不纳入版本库
```

## 安装

把整个 `engineering-paper-cn` 目录放到平台的 skills 目录：

- 豆包 / 字节工作区：`workspace/.user_skills/engineering-paper-cn/`
- Claude Code：`~/.claude/skills/engineering-paper-cn/`
- 其他支持 `SKILL.md` 的框架：放入对应 skills 目录，或直接加载 `SKILL.md`。

不支持安装的平台：把 `SKILL.md`、`assets/style.json` 和示例图作为资料上传，或直接粘贴 `SKILL.md` 内容。平台没有代码执行能力时，只索取 LaTeX 源、SVG 或绘图说明，不要要求它虚报已生成文档。

## 运行示例

要求 Python 3.10+ 与依赖：

```bash
pip install numpy matplotlib pillow python-docx lxml
# 公式转换另需 Pandoc 3.x；也可 pip install pypandoc_binary 获得便携二进制
```

在任意工作目录运行即可（图件和 `example.docx` 会输出到当前目录；仓库只保留源码与标记源，示例图与 DOCX 均由脚本生成）：

```bash
python <技能目录>/scripts/demo.py          # 生成 图件/ 下 7 组 PNG/SVG/PDF
python <技能目录>/scripts/layout.py        # 生成 example.docx
python <技能目录>/scripts/check_docx.py example.docx
```

- `demo.py` 与 `layout.py` 默认使用 Windows 自带的宋体、黑体；缺少字体时替换脚本中的字体名并重新检查字号与换行。
- `layout.py` 通过 `example/source.txt` 的标记语法读取内容：`@` 章、`#` 节、`##` 子节、`!` 图号|中文|英文|宽度毫米、`:` 表号|中文|英文|各列宽毫米、`/` 单行单元格（竖线分隔）、`=` 独行 LaTeX、`%` 换页、`;` 引文。
- `assets/style.json` 是跨工具参数说明，脚本内置相同默认值，不会自动读取该文件；修改样式时请同步脚本或让脚本读取它。
- 脚本是示例起点，不是通用排版引擎；换课题时需同时修改图形几何、符号、源稿和页眉。`check_docx.py` 只辅助定位结构问题，不能判定电路物理正确性或替代人工看图和逐页目检。

## 可直接复制的指令

> 阅读附件中的 SKILL.md 和样式参数，按照中文电气工程论文风格，用我提供的任务书与数据撰写【题目】。只学习示例的图文组织，禁止套用示例的研究内容。先整理证据和图表清单，再生成正文、可编辑公式、三线表、器件级原理图及必要的流程图。按最终印刷尺寸逐页检查，交付 Word、PDF、可修改图源和假设清单。不能验证的项目单列，不要虚构结果。

## 适用范围与边界

- 默认参数面向中文电气工程类论文与毕业设计，其他工科可沿用排版与图形检查方法；用户模板或学校规定优先于技能默认值。
- 本技能自带示例图与示例源稿，不包含任何原论文截图、个人路径或历史会话依赖。
- 软件检查不能替代人工目检、电路评审与数据核实。

## License

[MIT](LICENSE)