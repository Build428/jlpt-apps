#!/usr/bin/env python3
"""Add a message to feed/inbox.json so the 日檢幫手 app shows it and sends a notification.

Run inside a clone of Build428/jlpt-apps with push access:
    python3 scripts/post-message.py "標題" "內文" [--from Claude]
It pulls, prepends the message (keeps the newest 60), commits and pushes.
Changes under feed/ do not trigger a new app build.
"""
import json, subprocess, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = ROOT / 'feed' / 'inbox.json'

def git(*args):
    subprocess.run(['git', '-C', str(ROOT), *args], check=True)

def main():
    args = sys.argv[1:]
    sender = 'Claude'
    if '--from' in args:
        i = args.index('--from'); sender = args[i + 1]; del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    title, body = args
    git('pull', '-q', '--rebase', 'origin', 'main')
    feed = json.loads(FEED.read_text(encoding='utf-8'))
    now = datetime.now(timezone(timedelta(hours=8)))
    msg = {'id': now.strftime('%Y%m%d-%H%M%S'), 'at': now.isoformat(timespec='seconds'),
           'from': sender, 'title': title, 'body': body}
    feed['messages'] = [msg] + feed.get('messages', [])[:59]
    FEED.write_text(json.dumps(feed, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    git('add', str(FEED))
    git('-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', 'commit', '-q', '-m', f'訊息：{title}')
    git('-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD:main')
    print('sent', msg['id'])

if __name__ == '__main__':
    main()
