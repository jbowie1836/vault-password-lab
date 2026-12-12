# Vault password lab · before

**Fictional data only.** This training commit embeds twelve different passwords in PostgreSQL, MySQL and MongoDB connection strings. Every host uses the reserved `.invalid` domain. No real accounts exist and the program makes no database connections.

Open `app.py` to see the problem. The next version will replace these literals with a single, scoped Vault KV v2 read. The historical examples intentionally stay in Git; never do that with active credentials.
