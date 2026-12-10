while [ ! -f /books/.kiunit-library-ready ]; do sleep 2; done
mkdir -p /config
if [ ! -f /config/.kiunit-calibre-web-ready ]; then
  if [ ! -s /config/app.db ]; then
    touch /config/.kiunit-calibre-web-admin-pending
  fi
  if [ -f /config/.kiunit-calibre-web-admin-pending ]; then
    /lsiopy/bin/python3 /app/calibre-web/cps.py -p /config/app.db -s "admin:$KI_WEB_PASSWORD"
  fi
  /lsiopy/bin/python3 - <<'PY'
import sqlite3
with sqlite3.connect('/config/app.db') as db:
    row=db.execute('SELECT id, config_calibre_dir FROM settings ORDER BY id LIMIT 1').fetchone()
    if row is None:
        raise RuntimeError('Calibre-Web did not initialize its application settings')
    if not row[1]:
        db.execute('UPDATE settings SET config_calibre_dir = ? WHERE id = ?',('/books',row[0]))
PY
  touch /config/.kiunit-calibre-web-ready
  rm -f /config/.kiunit-calibre-web-admin-pending
fi
exec /init
