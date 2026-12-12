/**
 * Creator Studio – Cohort 1 Applications
 * Bound to the Google Sheet "Creator Studio – Cohort 1 Applications".
 * Deployed as a web app (Execute as: me, Who has access: Anyone).
 * The Apply form on creatorstudiobyrfs.com POSTs here; each application becomes one row.
 */
var HEADERS = ['Submitted at', 'Name', 'Email', 'Creator type', 'Instagram / YouTube link', 'Challenges in content creation', 'Page'];

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.website) return json_({ ok: true }); // honeypot: bots fill this hidden field

  var name = clean_(p.name, 120), email = clean_(p.email, 200), type = clean_(p.type, 80);
  var link = clean_(p.link, 300), challenges = clean_(p.challenges, 3000), page = clean_(p.page, 200);
  if (!name || !email || !type || !challenges || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return json_({ ok: false, error: 'missing' });
  }

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var sh = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sh.getLastRow() === 0) {
      sh.appendRow(HEADERS);
      sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
      sh.setFrozenRows(1);
    }
    sh.appendRow([new Date(), name, email, type, link, challenges, page]);
  } finally {
    lock.releaseLock();
  }
  return json_({ ok: true });
}

function doGet() {
  return json_({ ok: true, service: 'Creator Studio applications' });
}

// Trim, cap length, and stop spreadsheet formula injection.
function clean_(v, max) {
  v = String(v == null ? '' : v).trim().slice(0, max);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
