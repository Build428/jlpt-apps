#!/usr/bin/env python3
"""Add a message to feed/inbox.json on GitHub so the 日檢幫手 app shows it and notifies.

Usage: python3 scripts/post-message.py "標題" "內文" [--from Claude]
Needs `gh` with push access to Build428/jlpt-apps. Keeps the newest 60 messages.
"""
import base64, json, subprocess, sys
from datetime import datetime, timezone, timedelta

REPO = 'Build428/jlpt-apps'
PATH = 'feed/inbox.json'

def gh(*args, data=None):
    out = subprocess.run(['gh', 'api', *args], input=data, capture_output=True, text=True)
    if out.returncode:
        sys.exit(out.stderr or out.stdout)
    return json.loads(out.stdout) if out.stdout.strip() else {}

def main():
    args = sys.argv[1:]
    sender = 'Claude'
    if '--from' in args:
        i = args.index('--from'); sender = args[i + 1]; del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    title, body = args
    cur = gh(f'repos/{REPO}/contents/{PATH}?ref=main')
    feed = json.loads(base64.b64decode(cur['content']).decode())
    now = datetime.now(timezone(timedelta(hours=8)))
    msg = {'id': now.strftime('%Y%m%d-%H%M%S'), 'at': now.isoformat(timespec='seconds'),
           'from': sender, 'title': title, 'body': body}
    feed['messages'] = [msg] + feed.get('messages', [])[:59]
    payload = json.dumps({
        'message': f'訊息：{title}',
        'content': base64.b64encode(json.dumps(feed, ensure_ascii=False, indent=1).encode()).decode(),
        'sha': cur['sha'], 'branch': 'main'})
    gh('-X', 'PUT', f'repos/{REPO}/contents/{PATH}', '--input', '-', data=payload)
    print('sent', msg['id'])

if __name__ == '__main__':
    main()
