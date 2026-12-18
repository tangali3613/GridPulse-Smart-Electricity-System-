import re
import subprocess

html_path = r'C:\Users\KALLU\.gemini\antigravity\scratch\GridPulse\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix multiple async keywords on resetE2
content = re.sub(r'(async\s+)+function resetE2\(\)', 'async function resetE2()', content)

# Check any other async async in file
content = re.sub(r'\b(async\s+)+async\b', 'async', content)

# Let's fix all unescaped newlines inside strings in the script
script_start = content.find('<script>')
script_end = content.rfind('</script>')

if script_start != -1 and script_end != -1:
    before = content[:script_start + len('<script>')]
    script_body = content[script_start + len('<script>'):script_end]
    after = content[script_end:]

    def escape_newlines_in_strings(code):
        result = []
        i = 0
        n = len(code)
        while i < n:
            char = code[i]
            if char == '"':
                result.append('"')
                i += 1
                while i < n:
                    c = code[i]
                    if c == '\\':
                        result.append(c)
                        if i + 1 < n:
                            result.append(code[i+1])
                            i += 2
                        else:
                            i += 1
                    elif c == '"':
                        result.append(c)
                        i += 1
                        break
                    elif c == '\r':
                        if i + 1 < n and code[i+1] == '\n':
                            result.append('\\n')
                            i += 2
                        else:
                            result.append('\\n')
                            i += 1
                    elif c == '\n':
                        result.append('\\n')
                        i += 1
                    else:
                        result.append(c)
                        i += 1
            elif char == "'":
                result.append("'")
                i += 1
                while i < n:
                    c = code[i]
                    if c == '\\':
                        result.append(c)
                        if i + 1 < n:
                            result.append(code[i+1])
                            i += 2
                        else:
                            i += 1
                    elif c == "'":
                        result.append(c)
                        i += 1
                        break
                    elif c == '\r':
                        if i + 1 < n and code[i+1] == '\n':
                            result.append('\\n')
                            i += 2
                        else:
                            result.append('\\n')
                            i += 1
                    elif c == '\n':
                        result.append('\\n')
                        i += 1
                    else:
                        result.append(c)
                        i += 1
            elif char == '`':
                # In template literals, real newlines are allowed!
                result.append('`')
                i += 1
                while i < n:
                    c = code[i]
                    if c == '\\':
                        result.append(c)
                        if i + 1 < n:
                            result.append(code[i+1])
                            i += 2
                        else:
                            i += 1
                    elif c == '`':
                        result.append(c)
                        i += 1
                        break
                    else:
                        result.append(c)
                        i += 1
            else:
                result.append(char)
                i += 1
        return ''.join(result)

    cleaned_script = escape_newlines_in_strings(script_body)
    new_content = before + cleaned_script + after
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Fixed unescaped newlines in script strings.")

    # Write temp_check.js
    temp_js = r'C:\Users\KALLU\.gemini\antigravity\scratch\GridPulse\temp_check.js'
    with open(temp_js, 'w', encoding='utf-8') as f:
        f.write(cleaned_script)

    res = subprocess.run(['node', '--check', temp_js], capture_output=True, text=True)
    if res.returncode == 0:
        print("SUCCESS! node --check passed with NO ERRORS!")
    else:
        print("node --check error:")
        print(res.stderr)
        print(res.stdout)
