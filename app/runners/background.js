// Runs in Capacitor Background Runner (about every 15 minutes while the app is closed).
// Checks the message feed and shows a notification for each message not seen yet.
const API = 'https://api.github.com/repos/Build428/jlpt-apps/contents/feed/inbox.json?ref=main';
const RAW = 'https://raw.githubusercontent.com/Build428/jlpt-apps/main/feed/inbox.json';

async function loadFeed() {
  let res = await fetch(API, { headers: { Accept: 'application/vnd.github.raw+json' } });
  if (!res.ok) res = await fetch(RAW + '?t=' + Date.now());
  if (!res.ok) throw new Error('feed ' + res.status);
  return JSON.parse(await res.text());
}

function idNum(id) {
  // Stable 31-bit notification id derived from the message id.
  let h = 0;
  for (let i = 0; i < id.length; i++) h = (h * 31 + id.charCodeAt(i)) | 0;
  return 1000 + (Math.abs(h) % 2000000000);
}

addEventListener('checkInbox', async (resolve, reject) => {
  try {
    const feed = await loadFeed();
    const msgs = (feed.messages || []).slice().sort((a, b) => (a.at < b.at ? -1 : 1));
    const last = (CapacitorKV.get('lastNotified') || {}).value || '';
    const fresh = msgs.filter((m) => m.at > last);
    if (!last) {
      // First run: remember the newest message without flooding old ones.
      if (msgs.length) CapacitorKV.set('lastNotified', msgs[msgs.length - 1].at);
      resolve();
      return;
    }
    const now = new Date();
    fresh.slice(-3).forEach((m, i) => {
      CapacitorNotifications.schedule([
        {
          id: idNum(m.id),
          title: m.title || '日檢幫手',
          body: m.body || '',
          largeBody: m.body || '',
          scheduleAt: new Date(now.getTime() + 1000 + i * 500),
          smallIcon: 'ic_stat_notify',
          autoCancel: true,
          extra: { inbox: m.id },
        },
      ]);
    });
    if (fresh.length) CapacitorKV.set('lastNotified', fresh[fresh.length - 1].at);
    resolve();
  } catch (e) {
    console.error('checkInbox failed: ' + e);
    resolve();
  }
});

// The app calls this when the user has read the inbox, so old messages are not re-notified.
addEventListener('markSeen', (resolve, reject, args) => {
  try {
    if (args && args.at) {
      const last = (CapacitorKV.get('lastNotified') || {}).value || '';
      if (args.at > last) CapacitorKV.set('lastNotified', args.at);
    }
    resolve();
  } catch (e) {
    resolve();
  }
});
