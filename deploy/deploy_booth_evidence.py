import os
#!/usr/bin/env python3
# 部署展位一页纸与证据核验页到 huodouai.com/ras/（改前备份）
import json, sys, time, gzip, base64, hashlib
sys.path.insert(0, os.environ.get("ZY_ROOT", "./zongyuan-root"))
import urllib3; urllib3.disable_warnings()
_orig = __import__('requests').Session.request
__import__('requests').Session.request = lambda self,*a,**kw: (kw.update({'verify': False}) or _orig(self,*a,**kw))
from tencentcloud.common import credential
from tencentcloud.tat.v20201028 import tat_client, models
c = json.load(open(os.environ.get("WORKSPACE", ".") + "/ZONGYUAN-ROOT/sync/tencent_credentials.local.json"))
cli = tat_client.TatClient(credential.Credential(c['secret_id'], c['secret_key']), c['region'])
INSTANCE = 'lhins-laotwc5e'

FILES = [
    (os.environ.get("WORKSPACE", ".") + "/浦客松展位一页纸.html", 'booth-a4.html'),
    (os.environ.get("WORKSPACE", ".") + "/浦客松证据核验页.html", 'evidence.html'),
]

def run(script, timeout=120):
    r = models.RunCommandRequest()
    r.InstanceIds = [INSTANCE]
    r.Content = base64.b64encode(script.encode()).decode()
    r.Timeout = timeout
    r.CommandName = 'zr-ras-pages-' + str(int(time.time())) + '-' + str(int(time.time() % 1000))
    inv_id = json.loads(cli.RunCommand(r).to_json_string())['InvocationId']
    status = ''
    for _ in range(60):
        time.sleep(3)
        q = models.DescribeInvocationsRequest(); q.InvocationIds = [inv_id]
        status = json.loads(cli.DescribeInvocations(q).to_json_string())['InvocationSet'][0]['InvocationStatus']
        if status in ('SUCCESS','FAILED','TIMEOUT','PART_FAILED'): break
    q2 = models.DescribeInvocationTasksRequest()
    f = models.Filter(); f.Name='invocation-id'; f.Values=[inv_id]; q2.Filters=[f]
    res = json.loads(cli.DescribeInvocationTasks(q2).to_json_string())
    out = ''
    for t in res.get('InvocationTaskSet', []):
        tr = t.get('TaskResult') or {}
        out += base64.b64decode(tr.get('Output') or '').decode(errors='replace')
    return status, out[:400]

for local, remote in FILES:
    HTML = open(local, 'rb').read()
    MD5 = hashlib.md5(HTML).hexdigest()
    GZB64 = base64.b64encode(gzip.compress(HTML, 9)).decode()
    CHUNK = 48000
    chunks = [GZB64[i:i+CHUNK] for i in range(0, len(GZB64), CHUNK)]
    print(f'== {remote}: bytes={len(HTML)} md5={MD5} chunks={len(chunks)}', flush=True)
    st, out = run(f"set -e; D=${WEB_ROOT:-./wwwroot}/ras; [ -f $D/{remote} ] && cp -a $D/{remote} $D/{remote}.bak-$(date +%Y%m%d-%H%M%S); rm -f /tmp/raspage.b64; echo INIT_OK")
    print('init:', st, out, flush=True)
    if 'INIT_OK' not in out: sys.exit(1)
    for n, ch in enumerate(chunks):
        esc = ch.replace("'", "'\\''")
        st, out = run(f"printf '%s' '{esc}' >> /tmp/raspage.b64 && echo C{n}_OK")
        if f'C{n}_OK' not in out:
            print('chunk fail', n, st, out, flush=True); sys.exit(1)
    final = f'''set -e
base64 -d /tmp/raspage.b64 | gunzip > /tmp/raspage-new.html
MD5ON=$(md5sum /tmp/raspage-new.html | awk '{{print $1}}')
mv /tmp/raspage-new.html ${WEB_ROOT:-./wwwroot}/ras/{remote}
echo "SIZE=$(wc -c < ${WEB_ROOT:-./wwwroot}/ras/{remote}) MD5ON=$MD5ON EXPECT={MD5}"
[ "$MD5ON" = "{MD5}" ] && echo DEPLOY_DONE
rm -f /tmp/raspage.b64'''
    st, out = run(final, timeout=180)
    print('final:', st, out, flush=True)
    if 'DEPLOY_DONE' not in out: sys.exit(1)
print('ALL_DONE')
