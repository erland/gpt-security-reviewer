# Migration till GPT Byggaren 1.7.1

Källa: erland/gpt-security-reviewer, main commit bbeefd8ccaac5692bd0fdb94a27cc12284e45226; senaste publicerade tagg v1.7.6. Ny projektversion 1.8.0. Arbetsflöde: GitHub.

1. Inventering av alla 250 källfiler med verifierade blob-hashar.
2. Projektmodell: behåll security-review Skill, explicit resource closure, stateful granskningsmodell; normalisera runtime-target-kontrakt till 2. Claude Plugin är ett aktivt distributionsmål med reducerad värdparitet.
3. Byggmotor: installerad originalmotor 1.7.1 klarade SHA-256, installation och sexmåls-smoke. Automatisk kopieringsmigrering krävde manuell profilnormalisering eftersom äldre filnamnsmönster/artifact types skiljde sig.
4. Distributioner: sex runtime-ZIP, projekt-ZIP och rapport-Engine. Engine är nu generiskt paketerad och ingår i leveransmanifest och SHA-256. Äldre specialpaketeraren avlägsnad först efter exekvering av samma rapportkedja i den nya Engine. Nytt självtest kontrollerar giltig rapport samt avvisning av ogiltigt schema och coverage.
5. Hygiene: README, PROJECT, STATUS, utvecklingsplan, releasechecklista och aktuella workflows uppdaterade; historiska migrationsdokument bevarade. Dubbel installation/dubbla releaseuppladdningar borttagna.
6. Lokal slutverifiering: kanonisk lint (0 fel, GP504: 5 stödresurser) och projektspecifik lint; domänvalidatorer, distribuerade rapportverktyg, Engine, Word/PDF, release readiness och reproducerbarhetskontroll. CI på faktisk GitHub-commit, publicerad release, språkmodellseval och hostacceptans återstår.

Ingen ändring av säkerhetsgranskningens metod eller rapportformat. Engine kräver Python, jsonschema, python-docx och LibreOffice för PDF. Claude Plugin kan bära samma Skill men verklig runtimeförmåga måste verifieras i värden.
