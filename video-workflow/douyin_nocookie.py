#!/usr/bin/env python3
"""免cookie抖音下载: 短链->aweme_id->api.amemv.com详情->aweme.snssdk.com直链 (逻辑源自 jiuhunwl/short_videos MIT)"""
import re, sys, json, subprocess, pathlib
UA_M='Mozilla/5.0 (Linux; Android 13; 2210132C Build/TKQ1.220829.002) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Mobile Safari/537.36'
def curl(args): return subprocess.run(['curl','-sk','--max-time','60']+args,capture_output=True,text=True).stdout
def aweme_id(url):
    m=re.search(r'(?:video|note)/(\d{15,20})',url)
    if m: return m.group(1)
    eff=curl(['-L','-o','/dev/null','-w','%{url_effective}','-A',UA_M,url]).strip()
    m=re.search(r'(?:video|note)/(\d{15,20})',eff)
    return m.group(1) if m else None
def download(url,out):
    aid=aweme_id(url)
    if not aid: raise SystemExit('no aweme_id')
    raw=curl(['-A',UA_M,'-H','Accept: application/json',f'https://api.amemv.com/aweme/v1/aweme/detail/?aweme_id={aid}&aid=6383&device_platform=web&version_code=190500&version_name=19.5.0'])
    d=json.loads(raw); assert d.get('status_code')==0, d.get('status_code')
    a=d['aweme_detail']; uri=a['video']['play_addr']['uri']
    play=f'https://aweme.snssdk.com/aweme/v1/play/?video_id={uri}&ratio=1080p&line=0'
    subprocess.run(['curl','-skL','--max-time','900','-A',UA_M,'-e','https://www.douyin.com/','-o',out,play],check=True)
    meta={'aweme_id':aid,'desc':a.get('desc'),'author':(a.get('author') or {}).get('nickname'),'duration_ms':a['video'].get('duration')}
    pathlib.Path(out).with_suffix('.meta.json').write_text(json.dumps(meta,ensure_ascii=False))
    print(json.dumps(meta,ensure_ascii=False))
if __name__=='__main__': download(sys.argv[1],sys.argv[2])
