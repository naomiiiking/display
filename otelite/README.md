I was running into crash issues on the Pi. I added [otelite](https://github.com/QuesmaOrg/otelite) where the display sends logs at
at `localhost:4318`. otelite stores them in SQLite, so they survive crashes and reboots.

```sh
sudo otelite query -db /var/lib/otelite/otel.db \
  "SELECT timestamp, severity_text, body FROM logs ORDER BY id DESC LIMIT 50"

sudo otelite query -db /var/lib/otelite/otel.db \
  "SELECT timestamp, raw_json FROM logs WHERE severity_text='FATAL' ORDER BY id DESC LIMIT 1"
```