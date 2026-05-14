import re
from pathlib import Path

tex_path = Path("outputs/work_2026A_长江流域人类活动对长江渔业生态的影响/final/MathModeling_Paper.tex")
text = tex_path.read_text(encoding="utf-8")

# 1. 修复 $$... \tag{X}$$ 为 \begin{equation}...\end{equation}
# 注意: 先处理包含 aligned 的多行公式

def replace_tagged_equations(content):
    # 处理多行 aligned 公式
    pattern1 = re.compile(r'\$\$\\begin\{aligned\}(.*?)\\end\{aligned\}\s*\\tag\{(\d+)\}\$\$', re.DOTALL)
    def repl1(m):
        body = m.group(1).strip()
        num = m.group(2)
        return f'\\begin{{equation}} \\begin{{aligned}}{body}\\end{{aligned}} \\end{{equation}}'
    content = pattern1.sub(repl1, content)
    
    # 处理单行公式
    pattern2 = re.compile(r'\$\$(.*?)\\tag\{(\d+)\}\s*\$\$', re.DOTALL)
    def repl2(m):
        body = m.group(1).strip()
        num = m.group(2)
        return f'\\begin{{equation}}{body}\\end{{equation}}'
    content = pattern2.sub(repl2, content)
    
    return content

text = replace_tagged_equations(text)

# 2. 修复第72行附近的公式错误
# (u-u^\textit{)^2+(v-v^}) -> (u-u^*)^2+(v-v^*)^2
text = text.replace('(u-u^\\textit{)^2+(v-v^})^2+(w-w^*)^2]', '(u-u^*)^2+(v-v^*)^2+(w-w^*)^2]')

# 3. 修复 \mathbf 在文本模式中的问题 - 将 \mathbf{f} 改为 $\mathbf{f}$
# 检查是否有这种模式
text = text.replace('构造函数$L=\\frac{1}{2}[(u-u^*)^2+(v-v^*)^2+(w-w^*)^2]$，禁渔前系统雅可比矩阵特征值实部$\\lambda_{max}$决定局部稳定性。', 
                     '构造函数$L=\\frac{1}{2}[(u-u^*)^2+(v-v^*)^2+(w-w^*)^2]$，禁渔前系统雅可比矩阵$\\mathbf{J}=\\partial\\mathbf{f}/\\partial\\mathbf{N}|_{\\mathbf{N}^*}$的特征值决定局部稳定性。')

# 4. 修复 abstract 结构
# 找到摘要部分并提取内容
abstract_match = re.search(r'\\section\{\s*摘要\s*\}(.*?)(?=\\section\{)', text, re.DOTALL)
if abstract_match:
    abstract_content = abstract_match.group(1).strip()
    # 移除 abstract_content 前后的 $$ 公式换行问题等
    
    # 构造新的文档开头
    new_preamble = r'''\documentclass{mcmthesis}
\mcmsetup{
    CTeX = true,
    tcn = 00000000,
    problem = A,
    sheet = true,
    titleinsheet = true,
    keywordsinsheet = true,
    titlepage = false,
    abstract = true
}

\usepackage{palatino}
\usepackage{ctex}
\usepackage{booktabs}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage{listings}
\usepackage{xcolor}

\title{长江十年禁渔对渔业生态影响的定量评估}
\keywords{长江流域；十年禁渔；种群动力学；食物链模型；生态恢复}

\begin{document}
\begin{abstract}
''' + abstract_content + '''
\end{abstract}
\maketitle
'''
    
    # 移除旧的 preamble 和摘要部分
    old_preamble_end = abstract_match.end()
    text = new_preamble + text[old_preamble_end:]

# 5. 确保图片路径正确 - 已经是 stage_7_charts/xxx.png，现在图片已复制到 final/stage_7_charts/
# 路径已经是相对路径，应该没问题了

tex_path.write_text(text, encoding="utf-8")
print("Tex file fixed.")
