#!/usr/bin/env python3
import argparse,json,sys
RISKY={"cookies":25,"history":20,"tabs":12,"webRequest":20,"webRequestBlocking":25,"downloads":15,"nativeMessaging":30,"debugger":35,"management":25,"clipboardRead":15,"geolocation":12,"<all_urls>":30,"*://*/*":30}
def analyze(manifest):
    perms=list(manifest.get("permissions",[]))+list(manifest.get("host_permissions",[]))
    findings=[{"permission":p,"risk":RISKY[p]} for p in perms if p in RISKY]
    score=min(100,sum(f["risk"] for f in findings))
    return {"name":manifest.get("name"),"version":manifest.get("version"),"manifest_version":manifest.get("manifest_version"),"permissions":perms,"score":score,"level":"High risk" if score>=60 else "Review carefully" if score>=25 else "Lower risk","findings":findings}
def main():
    a=argparse.ArgumentParser();a.add_argument("manifest");x=a.parse_args();print(json.dumps(analyze(json.load(open(x.manifest,encoding="utf-8"))),indent=2));return 0
if __name__=="__main__":sys.exit(main())
