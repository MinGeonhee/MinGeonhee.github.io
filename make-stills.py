# 목록용 작은 썸네일(assets/still/*.webp, 400x250)을 다시 만듦. ffmpeg 필요
# index.html의 media / thumb를 추가하거나 파일 내용을 바꿨을 때 실행: python make-stills.py
# 안 돌려도 사이트는 원본을 받아 그대로 보여줌 (느릴 뿐)
import os, re, subprocess
from concurrent.futures import ThreadPoolExecutor

html = open('index.html', encoding='utf-8').read()
srcs = {m for m in re.findall(r'''["']?(?:media|thumb)["']?\s*:\s*["'](assets/[^"']+)["']''', html) if os.path.exists(m)}
os.makedirs('assets/still', exist_ok=True)

def make(src):
    out = 'assets/still/' + src[len('assets/'):].replace('/', '_') + '.webp'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-frames:v', '1',
                    '-vf', 'scale=400:250:force_original_aspect_ratio=increase:flags=lanczos,crop=400:250',
                    '-c:v', 'libwebp', '-quality', '82', out], check=True)
    return os.path.getsize(out)

with ThreadPoolExecutor(4) as ex:
    sizes = list(ex.map(make, sorted(srcs)))
print(len(sizes), '개,', sum(sizes) // 1024, 'KB')
