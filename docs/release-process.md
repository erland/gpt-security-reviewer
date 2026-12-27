# Releaseprocess

GitHub Release-taggen styr releaseversionen; VERSION används lokalt.
CI och release installerar versionslåst GPT Byggaren 1.7.1. Publicera projekt-ZIP, Chat, OpenAI Plugin, Claude Project, Claude Skills, Claude Plugin, OpenCode, Engine ZIP samt SHA256SUMS.txt och DELIVERY-MANIFEST.json.
Release byggs efter release.published och samtliga gates före uppladdning. CI testar v0.0.0-ci.
