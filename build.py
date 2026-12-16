"""Build a dependency-free reader with all OCR text in the HTML."""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent
cards = []
for i in range(1, 75):
    text = (ROOT / f'tmp/pdfs/page-{i:02}.txt').read_text()
    cards.append(f'''<article id="page-{i}" data-page="{i}">
    <header><h2>Trang {i} <span>/ 74</span></h2><a href="#page-{i}" aria-label="Liên kết trang {i}">#{i}</a>
    <a href="original.pdf#page={i}" target="_blank" rel="noopener">Mở PDF ↗</a></header>
    <pre>{html.escape(text)}</pre>
    <details><summary>Xem bản quét · Trang {i}</summary><img src="pages/{i:02}.jpg" loading="lazy" width="1072" height="1515" alt="Bản quét trang {i}"></details></article>''')

template = '''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Tra cứu chương trình đào tạo Công nghệ thông tin Chất lượng cao, HCMUS, khóa 2023. Tìm kiếm có dấu hoặc không dấu trên 74 trang.">
<title>CTĐT CLC · CNTT · Khóa 2023</title>
<style>
:root{color-scheme:light;--ink:#172d32;--muted:#53676b;--line:#d5e0df;--accent:#07665d;--bg:#f3f6f4}*{box-sizing:border-box}html{scroll-padding-top:190px}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,sans-serif}a{color:var(--accent);text-underline-offset:3px}button,input,select{font:inherit}button,select{cursor:pointer}button,a,input,select,summary{touch-action:manipulation}:focus-visible{outline:3px solid #d99022;outline-offset:3px}.masthead{max-width:1040px;margin:auto;padding:44px 24px 24px}.eyebrow{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:750}h1{font-size:clamp(30px,5vw,48px);line-height:1.15;letter-spacing:-.04em;margin:12px 0}p{margin:12px 0;color:var(--muted)}.links{display:flex;flex-wrap:wrap;gap:10px 22px;font-size:14px}.toolbar{position:sticky;top:0;z-index:2;background:#f3f6f4f5;border-block:1px solid var(--line);backdrop-filter:blur(12px)}.tools{max-width:1040px;margin:auto;padding:16px 24px 10px}.controls{display:flex;gap:10px;align-items:center}.search{flex:1}label{display:block;font-size:13px;font-weight:650;margin-bottom:4px}input{width:100%;min-width:0;border:1px solid #aabdb8;border-radius:8px;background:white;padding:10px 13px;color:var(--ink)}select,button{border:1px solid #aabdb8;border-radius:8px;background:white;padding:10px 13px;color:var(--ink)}button:hover{background:#e1ede7}.jump{width:135px}#status{font-size:13px;color:var(--muted);margin:7px 0 0}main{max-width:1040px;margin:auto;padding:24px}article{background:white;border:1px solid var(--line);border-radius:12px;margin-bottom:24px;overflow:hidden;scroll-margin-top:8px}article header{display:flex;align-items:center;gap:18px;padding:15px 22px;border-bottom:1px solid var(--line);background:#fafcfb}h2{font-size:17px;margin:0;margin-right:auto}h2 span{font-size:13px;color:var(--muted);font-weight:400}article header a{font-size:13px}pre{font:15px/1.85 system-ui,sans-serif;white-space:pre-wrap;overflow-wrap:anywhere;margin:0;padding:22px 26px}mark{background:#ffe39c;color:#302100;border-radius:2px}details{border-top:1px solid var(--line)}summary{cursor:pointer;padding:12px 22px;color:var(--accent);font-size:14px}img{display:block;width:100%;height:auto;border-top:1px solid var(--line)}[hidden]{display:none!important}#empty{text-align:center;padding:50px 12px}footer{max-width:1040px;margin:auto;padding:8px 24px 40px;font-size:13px;color:var(--muted)}.note{font-size:13px;margin-top:18px}.skip{position:absolute;left:8px;top:-100px;background:white;padding:10px;z-index:5}.skip:focus{top:8px}@media(max-width:600px){.masthead{padding:28px 18px 20px}.tools{padding:12px 16px 8px}main{padding:16px 10px}.controls{flex-wrap:wrap}.search{flex-basis:100%}.jump{flex:1}select{width:100%}pre{padding:18px;font-size:14px}article header{padding:12px 16px;gap:12px}html{scroll-padding-top:230px}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}@media print{.toolbar,.links,details,.note,footer{display:none}article{break-inside:auto;border:0}article[hidden]{display:block!important}body{background:white}pre{font-size:11px}}
</style></head><body>
<a class="skip" href="#content">Đến nội dung</a>
<div class="masthead"><div class="eyebrow">ĐH Khoa học Tự nhiên · ĐHQG-HCM</div>
<h1>Chương trình đào tạo</h1><p>Công nghệ thông tin · Chất lượng cao · Khóa tuyển 2023</p>
<nav class="links" aria-label="Tải tài liệu"><a href="ctdt-clc-2023-searchable.pdf" download>↓ PDF tìm kiếm được</a><a href="ctdt-clc-2023.txt" download>↓ Văn bản TXT</a><a href="original.pdf">PDF gốc · 74 trang</a></nav>
<p class="note">Văn bản được nhận dạng tự động từ bản quét. Kiểm tra bản quét khi cần xác nhận tên môn học, số tín chỉ hoặc nội dung bảng.</p></div>
<section class="toolbar" aria-label="Tra cứu"><div class="tools"><div class="controls"><div class="search"><label for="search">Tìm trong tài liệu</label><input type="search" id="search" placeholder="Tên môn học, mã môn… có dấu hoặc không dấu" autocomplete="off" spellcheck="false"></div><div class="jump"><label for="jump">Đến trang</label><select id="jump"><option value="">Chọn trang</option>OPTIONS</select></div><div><label for="clear">&nbsp;</label><button id="clear" type="button">Xóa tìm kiếm</button></div></div><nav class="links" aria-label="Truy cập nhanh"><a id="major-shortcut" href="#chuyen-nganh-cong-nghe-thong-tin">Chuyên ngành Công nghệ thông tin · Trang 22 ↗</a></nav><p id="status" role="status" aria-live="polite">74 trang · Có thể dùng Ctrl+F hoặc ⌘F</p></div></section>
<main id="content">CARDS<p id="empty" hidden>Không tìm thấy kết quả. Thử từ khóa ngắn hơn hoặc mã môn học.</p></main>
<footer>CTĐT CLC · CNTT · Khóa 2023 · Bản tra cứu từ CTDT_CLC_Khoa-2023-1.pdf</footer>
<script>
const input=document.querySelector('#search'),status=document.querySelector('#status'),articles=[...document.querySelectorAll('article')];
function normalize(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase()}
const pages=articles.map(el=>{const pre=el.querySelector('pre'),text=pre.textContent;let normalized='',map=[];for(let offset=0;offset<text.length;){const char=String.fromCodePoint(text.codePointAt(offset)),value=normalize(char);for(const c of value){normalized+=c;map.push(offset)}offset+=char.length}map.push(text.length);return{el,pre,text,normalized,map}});
function search(){const q=normalize(input.value.trim());let count=0,visible=0;for(const page of pages){const ranges=[];let start=0;if(q)while((start=page.normalized.indexOf(q,start))!==-1){ranges.push([page.map[start],page.map[start+q.length]]);start+=q.length}page.el.hidden=!!q&&!ranges.length;if(!page.el.hidden)visible++;page.pre.replaceChildren();let end=0;for(const [a,b]of ranges){page.pre.append(document.createTextNode(page.text.slice(end,a)));const mark=document.createElement('mark');mark.textContent=page.text.slice(a,b);page.pre.append(mark);end=b}page.pre.append(document.createTextNode(page.text.slice(end)));count+=ranges.length}status.textContent=q?`${count} kết quả · ${visible} / 74 trang`:'74 trang · Có thể dùng Ctrl+F hoặc ⌘F';document.querySelector('#empty').hidden=visible>0;attachSectionAnchor()}
let timer;input.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(search,120)});
document.querySelector('#clear').addEventListener('click',()=>{clearTimeout(timer);input.value='';search();input.focus()});
document.querySelector('#jump').addEventListener('change',event=>{if(!event.target.value)return;clearTimeout(timer);input.value='';search();location.hash='page-'+event.target.value;event.target.value=''});
function attachSectionAnchor(){const pre=pages[21].pre,heading='7.2.2.9 Chuyên ngành Công nghệ thông tin';if(pre.querySelector('#chuyen-nganh-cong-nghe-thong-tin'))return;const walker=document.createTreeWalker(pre,NodeFilter.SHOW_TEXT);let node;while(node=walker.nextNode()){const start=node.textContent.indexOf(heading);if(start<0)continue;const text=node.splitText(start);text.splitText(heading.length);const anchor=document.createElement('span');anchor.id='chuyen-nganh-cong-nghe-thong-tin';text.replaceWith(anchor);anchor.append(text);break}}
attachSectionAnchor();
document.querySelector('#major-shortcut').addEventListener('click',event=>{if(location.hash===event.currentTarget.hash){event.preventDefault();revealHash()}});
function revealHash(){if(location.hash==='#chuyen-nganh-cong-nghe-thong-tin'){clearTimeout(timer);input.value='';search();const target=document.getElementById('chuyen-nganh-cong-nghe-thong-tin');window.scrollTo(0,target.getBoundingClientRect().top+window.scrollY-document.querySelector('.toolbar').getBoundingClientRect().height-16);return}const match=location.hash.match(/^#page-(\\d+)$/);if(match){clearTimeout(timer);input.value='';search();document.getElementById('page-'+match[1])?.scrollIntoView()}}
window.addEventListener('hashchange',revealHash);revealHash();
</script></body></html>'''
template = template.replace('CARDS', '\n'.join(cards)).replace('OPTIONS', ''.join(f'<option value="{i}">{i} / 74</option>' for i in range(1,75)))
(ROOT / 'docs/index.html').write_text(template)
(ROOT / 'docs/.nojekyll').touch()
print(f'Built {len(cards)} searchable pages.')
