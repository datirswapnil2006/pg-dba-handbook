# PostgreSQL Mini DBA Operations Handbook

Operational runbook covering Backup, Restore, Monitoring, and Security on Ubuntu 22.04.

## 1. Backup Procedures

1. Create a compressed, timestamped archive using `pg_dump`.
2. Schedule daily `02:00` execution via `cron` and prune backups older than 7 days.

```bash
sudo -u postgres pg_dump company_db | gzip > /var/backups/postgresql/company_db_$(date +%F_%H-%M-%S).sql.gz
0 2 * * * /usr/local/bin/pg_backup.sh company_db
find /var/backups/postgresql -name "company_db_*.sql.gz" -type f -mtime +7 -delete
