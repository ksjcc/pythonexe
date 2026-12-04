import json

path = r"D:\pytest\exp01\anaconda_projects\20244080205_李宇春_hw05.ipynb"
nb = json.load(open(path, encoding="utf-8"))

NEW = '''# 1.1 wget 下载 mobydick.txt
OFFICIAL_RAW = "https://raw.githubusercontent.com/KDDing/KDDing.github.io/main/books/data_analysis_slides/moby.txt"

MIRRORS = [
    "https://fastly.jsdelivr.net/gh/KDDing/KDDing.github.io@main/books/data_analysis_slides/moby.txt",
    "https://cdn.jsdelivr.net/gh/KDDing/KDDing.github.io@main/books/data_analysis_slides/moby.txt",
    "https://gh-proxy.com/raw.githubusercontent.com/KDDing/KDDing.github.io/main/books/data_analysis_slides/moby.txt",
]

TARGET = "mobydick.txt"
TARGET_PATH = os.path.join(WORK_DIR, TARGET)
EXPECT_LINES = 22655
MIN_SIZE = 1_100_000


def downloaded_ok():
    if not os.path.exists(TARGET_PATH):
        return False
    if os.path.getsize(TARGET_PATH) < MIN_SIZE:
        return False
    with open(TARGET_PATH, encoding="utf-8", errors="ignore") as f:
        head = f.readline()
    return "Moby Dick" in head


for url in [OFFICIAL_RAW] + MIRRORS:
    print("尝试地址：")
    print(url)
    for attempt in (1, 2):
        if os.path.exists(TARGET_PATH):
            os.remove(TARGET_PATH)
        p = sh(f'wget -q --timeout=30 --tries=1 -O {TARGET} "{url}"', cwd=WORK_DIR)
        size = os.path.getsize(TARGET_PATH) if os.path.exists(TARGET_PATH) else 0
        print(f"[第 {attempt} 次] 退出码 {p.returncode}，文件大小 {size} 字节")
        if p.returncode == 0 and downloaded_ok():
            print("[下载成功]")
            break
        print("[不可用] 换下一个地址")
    if downloaded_ok():
        break

if downloaded_ok():
    print("校验通过，原文已就绪")
else:
    print("所有地址都没取到完整原文，请检查网络")

_ = sh(f"ls -l {TARGET}; wc -l {TARGET}; head -3 {TARGET}", cwd=WORK_DIR)
'''

idx = 4
assert nb["cells"][idx]["cell_type"] == "code", nb["cells"][idx]["cell_type"]
nb["cells"][idx]["source"] = NEW.splitlines(keepends=True)
nb["cells"][idx]["outputs"] = []
nb["cells"][idx]["execution_count"] = None

json.dump(nb, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cell 4 replaced")
