import sys
sys.stdout.reconfigure(encoding='utf-8')

path = r"C:\Users\KALLU\.gemini\antigravity\scratch\GridPulse\build_index_html.py"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

# Fix mismatched alert quotes
c = c.replace('alert("Protected Result:\\n', 'alert(`Protected Result:\\n')
c = c.replace('alert("🚨 UNPROTECTED BUG OCCURRED:\\n', 'alert(`🚨 UNPROTECTED BUG OCCURRED:\\n')
c = c.replace('alert("Lock Timeout Triggered:\\n', 'alert(`Lock Timeout Triggered:\\n')
c = c.replace('alert("Crash Simulated:\\n', 'alert(`Crash Simulated:\\n')
c = c.replace('alert("Idempotency Filter (FR17):\\n', 'alert(`Idempotency Filter (FR17):\\n')
c = c.replace('alert("RBAC Security Check:\\n', 'alert(`RBAC Security Check:\\n')

with open(path, "w", encoding="utf-8") as f:
    f.write(c)

print("Fixed alert quotes in build_index_html.py")
