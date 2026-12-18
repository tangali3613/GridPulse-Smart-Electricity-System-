import re

path = r"C:\Users\KALLU\.gemini\antigravity\scratch\GridPulse\build_index_html.py"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

# 1. Remove "Show Teacher The Code" button
c = c.replace('<button class="eval-btn" id="btn_code" onclick="loadView(\'code\')">💻 "Show Teacher The Code"</button>', '')

# 2. In loadView: remove case 'code'
c = c.replace("case 'code': container.innerHTML = viewCode(); break;", "")

# 3. Remove viewCode and SOURCE_FILES
pattern = r'/\* =====================================================================\s+8\. "SHOW TEACHER THE CODE".*?(?=/\* =====================================================================\s+9\. 10 ACCEPTANCE TEST SUITE)'
c = re.sub(pattern, '', c, flags=re.DOTALL)

with open(path, "w", encoding="utf-8") as f:
    f.write(c)

print("Updated build_index_html.py to remove Show Teacher The Code.")
