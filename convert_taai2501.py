#!/usr/bin/env python3
"""
TAAI 2025（Springer splnproc 2501）Word 轉換工具
------------------------------------------------
提供三種模式：
1) pandoc：使用 reference .docx（由 splnproc2501.docm 另存）做 re-templating（建議）
2) python：純 python-docx，把內容貼入樣板 .docx，依 style_map.yaml 對映
3) latex：Word  LaTeX (llncs.cls) - 純 Python 實作

用法範例：
  # Pandoc 模式（建議）
  python convert_taai2501.py pandoc \
    --input  "your_paper.docx" \
    --reference "splnproc2501.docx" \
    --output "your_paper_TAAI2501.docx"

  # 純 Python 模式（備援）
  python convert_taai2501.py python \
    --input  "your_paper.docx" \
    --template "splnproc2501.docx" \
    --style-map "style_map.yaml" \
    --output "your_paper_TAAI2501.docx"

  # LaTeX 模式
  python convert_taai2501.py latex \
    --input "your_paper.docx" \
    --template "samplepaper.tex" \
    --output "your_paper.tex"
"""
import argparse
import sys
import re
from pathlib import Path

def _fail(msg: str, code: int = 2):
    print(f"[ERROR] {msg}", file=sys.stderr)
    sys.exit(code)

def _ok(msg: str):
    print(f"[OK] {msg}")

def _check_exists(p: Path, hint: str):
    if not p.exists():
        _fail(f"找不到 {hint}: {p}")

def run_pandoc(input_path: Path, reference_path: Path, output_path: Path):
    try:
        import pypandoc
    except Exception:
        _fail("未安裝 pypandoc，請先 pip install -r requirements.txt。")

    _check_exists(input_path, "輸入檔")
    _check_exists(reference_path, "reference 樣式檔（請由 .docm 另存為 .docx）")

    extra_args = ["--reference-doc", str(reference_path), "--standalone"]
    try:
        pypandoc.convert_file(
            str(input_path),
            to="docx",
            format="docx",
            outputfile=str(output_path),
            extra_args=extra_args
        )
    except OSError as e:
        _fail("系統找不到 Pandoc。請安裝 Pandoc 後再試。")
    except Exception as e:
        _fail(f"Pandoc 轉換失敗：{e}")
    _ok(f"Pandoc 轉換完成：{output_path}")

def run_latex(input_path: Path, template_path: Path, output_path: Path):
    try:
        from docx import Document
    except Exception:
        _fail("未安裝 python-docx，請先 pip install -r requirements.txt。")

    _check_exists(input_path, "輸入檔")
    _check_exists(template_path, "LaTeX 樣板檔")

    try:
        doc = Document(str(input_path))
    except Exception as e:
        _fail(f"讀取輸入 .docx 失敗：{e}")

    # 讀取 LaTeX 樣板
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
    except Exception as e:
        _fail(f"讀取 LaTeX 樣板失敗：{e}")

    # 轉換 Word 內容為 LaTeX
    latex_content = convert_docx_to_latex(doc)
    
    # 替換樣板中的內容
    if "<<CONTENT>>" in template_content:
        final_content = template_content.replace("<<CONTENT>>", latex_content)
    else:
        # 如果沒有占位符，在 \begin{document} 後插入內容
        final_content = template_content.replace("\\begin{document}", f"\\begin{{document}}\n{latex_content}")

    # 寫入輸出檔案
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(final_content)
    except Exception as e:
        _fail(f"寫入 LaTeX 檔案失敗：{e}")

    _ok(f"LaTeX 轉換完成：{output_path}")

def convert_docx_to_latex(doc):
    """將 Word 文件轉換為 LaTeX 格式"""
    latex_parts = []
    
    for para in doc.paragraphs:
        if not para.text.strip():
            continue
            
        style_name = getattr(getattr(para, "style", None), "name", "Normal") or "Normal"
        text = para.text.strip()
        
        # 處理不同樣式
        if "Heading 1" in style_name or "Title" in style_name:
            latex_parts.append(f"\\section{{{text}}}")
        elif "Heading 2" in style_name:
            latex_parts.append(f"\\subsection{{{text}}}")
        elif "Heading 3" in style_name:
            latex_parts.append(f"\\subsubsection{{{text}}}")
        elif "Abstract" in style_name:
            latex_parts.append(f"\\begin{{abstract}}\n{text}\n\\end{{abstract}}")
        elif "Keywords" in style_name:
            latex_parts.append(f"\\keywords{{{text}}}")
        elif "Caption" in style_name or "Figure Caption" in style_name:
            latex_parts.append(f"\\caption{{{text}}}")
        elif "Table Caption" in style_name:
            latex_parts.append(f"\\caption{{{text}}}")
        else:
            # 一般段落
            # 處理粗體、斜體等格式
            formatted_text = format_text_runs(para)
            latex_parts.append(formatted_text)
    
    # 處理表格
    for table in doc.tables:
        latex_parts.append(convert_table_to_latex(table))
    
    return "\n\n".join(latex_parts)

def format_text_runs(para):
    """格式化段落中的文字樣式"""
    text = ""
    for run in para.runs:
        run_text = run.text
        if run.bold:
            run_text = f"\\textbf{{{run_text}}}"
        if run.italic:
            run_text = f"\\textit{{{run_text}}}"
        if run.underline:
            run_text = f"\\underline{{{run_text}}}"
        text += run_text
    return text

def convert_table_to_latex(table):
    """將 Word 表格轉換為 LaTeX 格式"""
    if not table.rows:
        return ""
    
    latex_table = ["\\begin{table}[h]"]
    latex_table.append("\\centering")
    
    # 計算欄位數
    num_cols = len(table.columns)
    col_spec = "|" + "c|" * num_cols
    
    latex_table.append(f"\\begin{{tabular}}{{{col_spec}}}")
    latex_table.append("\\hline")
    
    for i, row in enumerate(table.rows):
        row_cells = []
        for cell in row.cells:
            cell_text = cell.text.strip().replace("&", "\\&").replace("%", "\\%")
            row_cells.append(cell_text)
        
        latex_table.append(" & ".join(row_cells) + " \\\\")
        if i == 0:  # 標題行後加線
            latex_table.append("\\hline")
    
    latex_table.append("\\hline")
    latex_table.append("\\end{tabular}")
    latex_table.append("\\end{table}")
    
    return "\n".join(latex_table)

def _copy_runs(src_para, dst_para):
    # 清空預設 run
    for r in list(dst_para.runs):
        r.clear()
    # 複製基本文字屬性
    for run in src_para.runs:
        new = dst_para.add_run(run.text)
        try:
            if run.bold: new.bold = True
            if run.italic: new.italic = True
            if run.underline: new.underline = True
            f = getattr(run, "font", None)
            if f:
                if getattr(f, "superscript", False): new.font.superscript = True
                if getattr(f, "subscript", False):   new.font.subscript = True
        except Exception:
            pass

def run_python(input_path: Path, template_path: Path, style_map_path: Path, output_path: Path):
    try:
        import yaml
        from docx import Document
    except Exception:
        _fail("未安裝 python-docx/pyyaml，請先 pip install -r requirements.txt。")

    _check_exists(input_path, "輸入檔")
    _check_exists(template_path, "樣板檔")
    _check_exists(style_map_path, "style_map.yaml")

    style_map = yaml.safe_load(style_map_path.read_text(encoding="utf-8")) or {}
    heading_map = style_map.get("heading_map", {})
    paragraph_map = style_map.get("paragraph_map", {})

    try:
        src = Document(str(input_path))
    except Exception as e:
        _fail(f"讀取輸入 .docx 失敗：{e}（注意：.docm 不支援，請先另存為 .docx）")
    try:
        dst = Document(str(template_path))
    except Exception as e:
        _fail(f"讀取樣板 .docx 失敗：{e}")

    # 尋找占位符 <<CONTENT>>（若樣板內有）
    placeholder_idx = None
    for i, p in enumerate(dst.paragraphs):
        if "<<CONTENT>>" in p.text:
            placeholder_idx = i
            p.clear()
            break

    def pick_style_name(src_style_name: str):
        # 標題對映優先
        if src_style_name:
            for h_src, h_dst in heading_map.items():
                if src_style_name.lower() == h_src.lower():
                    return h_dst
        # 一般段落對映
        return paragraph_map.get(src_style_name, None)

    def add_paragraph_like(src_para):
        sname = getattr(getattr(src_para, "style", None), "name", "Normal") or "Normal"
        target_style = pick_style_name(sname)

        p = dst.add_paragraph()
        if target_style:
            try:
                p.style = target_style
            except Exception:
                try:
                    p.style = dst.styles["Normal"]
                except Exception:
                    pass
        _copy_runs(src_para, p)
        # 對齊與縮排若需嚴格控制，可加強這裡的 mapping
        try:
            p.alignment = src_para.alignment
        except Exception:
            pass
        return p

    # 複製段落
    for para in src.paragraphs:
        add_paragraph_like(para)

    # 複製表格（文字為主；表格樣式依樣板預設）
    if src.tables:
        for tbl in src.tables:
            rows = len(tbl.rows)
            cols = len(tbl.columns)
            new_tbl = dst.add_table(rows=rows, cols=cols)
            for r in range(rows):
                for c in range(cols):
                    try:
                        new_tbl.cell(r, c).text = tbl.cell(r, c).text
                    except Exception:
                        pass

    try:
        dst.save(str(output_path))
    except Exception as e:
        _fail(f"儲存輸出失敗：{e}")
    _ok(f"Python 轉換完成：{output_path}")

def main():
    ap = argparse.ArgumentParser(prog="convert_taai2501.py", description="TAAI 2025 splnproc 2501 Word 轉換工具")
    sub = ap.add_subparsers(dest="mode", required=True)

    p1 = sub.add_parser("pandoc", help="使用 Pandoc + reference .docx（建議）")
    p1.add_argument("--input", required=True, help="輸入 .docx")
    p1.add_argument("--reference", required=True, help="Springer 樣式 reference .docx（由 splnproc2501.docm 另存）")
    p1.add_argument("--output", required=True, help="輸出 .docx")
    p1.set_defaults(func=lambda a: run_pandoc(Path(a.input), Path(a.reference), Path(a.output)))

    p2 = sub.add_parser("python", help="純 Python 將內容貼到樣板 .docx，並做基本樣式對映")
    p2.add_argument("--input", required=True, help="輸入 .docx")
    p2.add_argument("--template", required=True, help="Springer 樣板 .docx（由 splnproc2501.docm 另存）")
    p2.add_argument("--style-map", required=True, help="樣式對映 YAML（style_map.yaml）")
    p2.add_argument("--output", required=True, help="輸出 .docx")
    p2.set_defaults(func=lambda a: run_python(Path(a.input), Path(a.template), Path(a.style_map), Path(a.output)))

    p3 = sub.add_parser("latex", help="Word  LaTeX (llncs.cls) - 純 Python 實作")
    p3.add_argument("--input", required=True, help="輸入 Word 檔 (.docx)")
    p3.add_argument("--template", required=True, help="LaTeX 樣板 (samplepaper.tex)")
    p3.add_argument("--output", required=True, help="輸出 LaTeX 檔 (.tex)")
    p3.set_defaults(func=lambda a: run_latex(Path(a.input), Path(a.template), Path(a.output)))

    args = ap.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
