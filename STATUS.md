# Status – Säkerhetsgranskaren för IT-stöd

Projektversion **1.8.0**, GPT Byggaren **1.7.1**. Migrering från publicerad version 1.7.6. Tidigare migrationshistorik finns i docs/ och Git.

## Lokal verifiering

- Inventering: 250 versionshanterade källfiler, verifierade mot GitHub-blobbar.
- En befintlig modulär Skill; granskningsinstruktioner, Knowledge och granskningsschema bevarade.
- Sex aktiva runtime-mål, projekt-ZIP och separat Engine ZIP från samma kanoniska byggare.
- Kanonisk lint: 0 fel, 1 tidigare varning (GP504, fem deklarerade stödfiler).
- Domänkontroller, strukturella distributionstester, rapport- och integrity-gates samt Engine-självtest körda lokalt.
- GitHub Actions på migrationscommit, verklig release och funktionella tester i värdmiljöer återstår.

Se `docs/migration-gpt-byggaren-1.7.1.md` för migrationsbeslut och verifieringsgränser.
