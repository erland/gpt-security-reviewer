# Changelog

## [1.8.0] - 2026-12-27

- Migrerat till GPT Byggaren 1.7.1 med sex aktiva runtime-mål inklusive Claude Plugin.
- Rapport-Engine paketeras kanoniskt med verifierade resurser och exekverbart självtest; samma rapportlogik och integrity gate.
- CI och release använder versionslåst motor, åtta ZIP-arkiv och verifierade checksummor; inga Custom GPT-distributioner.
- Värdacceptans och publicerad release återstår.

## [0.1.0-rc.1] - 2026-08-29

### Added
- Canonical runtime-, review-, rapport- och leveranskontrakt.
- Teknik- och common security-profiler med falskpositivskydd.
- Structured findings, review summary och report schemas.
- Quick / Standard / Deep.
- Markdown, Confluence markup, Word och PDF.
- Chat ZIP och Custom GPT distributionsbuilders.
- GitHub Actions CI/release, taggbaserad versionering och SHA-256 checksums.
- Eval-/regressionssvit och V1 quality gate.

### Changed
- Standard/Deep-rapporter visar systemets huvudkomponenter, deployment, aktörer och externa integrationer före fynden.
- Ny strukturerad översikt över analyserade säkerhetsrelevanta flöden/attackytor med coverage-status.
- Rapportmodellen skyddar mot att saknad topologi eller integration presenteras som verifierad.

### Known limitations
Se `RELEASE-NOTES.md`.

- Steg 23: målgruppsingångar för utvecklare/säkerhetsgranskare, resultat/nästa steg i attackytekartan samt berörda komponenter och acceptance criteria per fynd.

### Step 25
- Added candidate finding register, adjudication and review integrity gate.
- Enforced deterministic report rendering and stricter DOCX/PDF table layout.


### GPT Builder 1.5.1 runtime alignment
- Added OpenAI Plugin as an active `equivalent_runtime_dependent` peer distribution.
- Packaged canonical security contracts, Knowledge, schemas and deterministic review/report tool resources.
- Preserved read-only target-source policy, workspace-authoritative review state, integrity gate and defensive reporting constraints.
- Added Plugin to release artifacts, checksums, delivery manifest and reproducibility validation.
