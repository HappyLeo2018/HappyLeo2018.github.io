import re
import sys

src_path = sys.argv[1] if len(sys.argv) > 1 else "raw.html"
out_path = sys.argv[2] if len(sys.argv) > 2 else "index.html"

src = open(src_path, encoding="utf-8").read()
orig_len = len(src)

# 1) 剔除 <head> 开头到 <meta charset> 之间豆包注入的壳（ccm 工具栏、base、slardar、collectEvent、MiaodaRuntime）
i = src.find("<head")
assert i > 0, "no <head> tag"
m = re.search(r'<meta charset="UTF-8"', src[i:])
assert m, "no charset anchor"
insert_start = src.find(">", i) + 1
insert_end = i + m.start()
segment = src[insert_start:insert_end]
assert len(segment) > 1000, "injection segment too small: %d" % len(segment)
clean = src[:i] + "<head>\n" + src[insert_end:]

# 2) 清掉编译期加的 data-inspector-id 属性
clean = re.sub(r'\s+data-inspector-id="[^"]*"', "", clean)

# 3) 硬校验：不能残留壳，也不能丢掉应用主体
for bad in ("MiaodaRuntime", "slardar", "app_17ku7b1jcey", "ccm-html-header", "collectEvent", "miaoda-html-comment"):
    assert bad not in clean, "residual: " + bad
for need in ("const CHAPTERS", "const EXAMS", "serviceWorker", "manifest.json"):
    assert need in clean, "missing: " + need
assert len(clean) > 400000, "too small: %d" % len(clean)

open(out_path, "w", encoding="utf-8").write(clean)
print("stripped %d -> %d bytes (-%d)" % (orig_len, len(clean), orig_len - len(clean)))
