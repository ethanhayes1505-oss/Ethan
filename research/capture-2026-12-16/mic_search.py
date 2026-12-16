import re,sys,subprocess,json,time,html,os
def search(kw):
    f='mic/'+kw+'.html'
    if not os.path.exists(f) or os.path.getsize(f)<5000:
        subprocess.run(['curl','-s','-m','40','-o',f,'https://www.made-in-china.com/products-search/hot-china-products/'+kw+'.html'])
        time.sleep(3)
    h=open(f,encoding='utf8',errors='ignore').read()
    out=[]
    for blk in re.split(r'<h2 class="product-name"',h)[1:]:
        m=re.search(r'<a title="([^"]+)"[^>]*?href="([^"]+)"',blk)
        if not m or m.group(1).startswith('Add to'):
            m2=re.search(r'<a[^>]*?href="([^"]+)"[^>]*?title="([^"]+)"',blk)
            if not m2: continue
            class M:
                def group(self,i): return m2.group(2) if i==1 else m2.group(1)
            m=M()
        pr=re.search(r'class="price">(.*?)</strong>',blk,re.S)
        price=re.sub(r'<[^>]+>','',pr.group(1)).strip() if pr else ''
        if not price:
            p2=re.search(r'US\s*\$\s*[\d.,]+(?:\s*-\s*[\d.,]+)?',re.sub(r'<[^>]+>','',blk[:3000]))
            price=p2.group(0) if p2 else ''
        mq=re.search(r'moq-new"><span\s+class="attribute"><span>([^<]+)',blk,re.S)
        co=re.search(r'class="compnay-name[^"]*"><span>([^<]+)',blk)
        out.append(dict(title=html.unescape(m.group(1)),url=m.group(2).split('?')[0],price=price,moq=(mq.group(1).strip() if mq else (re.search(r'Min\. Order:</strong>\s*([^<]+)',blk) or [0,''])[1].strip()),co=co.group(1) if co else ''))
    # image for each listing sits before its h2; collect in order
    imgs=re.findall(r'<img[^>]+(?:data-original|src)="(//image\.made-in-china\.com/[^"]+)"',h)
    return out,imgs
if __name__=='__main__':
    res={}
    for kw in sys.argv[1:]:
        o,imgs=search(kw); res[kw]=o
        print('##',kw,len(o))
        for i,x in enumerate(o[:14]): print(f"  {i+1}. {x['price']} | {x['moq']} | {x['title'][:95]} | {x['co'][:30]}")
    old=json.load(open('mic/results.json')) if os.path.exists('mic/results.json') else {}
    old.update(res); json.dump(old,open('mic/results.json','w'),indent=1)
