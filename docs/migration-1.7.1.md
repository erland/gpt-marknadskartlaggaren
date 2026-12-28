# Migration till GPT Byggaren 1.7.1

Källa: erland/gpt-marknadskartlaggaren, main, 76180a3b891fb822b20e62ebaf341cda9b988e58.
Projektversion 1.3.0 (föregående tagg v1.2.0).

1. Inventering: komplett Git-kopia, befintlig monolitisk instruktion och domänmaterial.
2. Modell: en sammanhållen Skill, explicit refs/assets, sex runtime-mål, historisk Custom GPT avstängd. De tidigare inaktiva Claude/OpenCode-målen byggs som portabla paket; inte aktiverade i användarens värdmiljö.
3. Motor: originalmotor 1.7.1, integritets- och självtest PASS; installerad oförändrad. Ingen egen Engine eftersom scripts endast är utvecklingsverktyg.
4. Distributioner: originalmotorn, domänkontrakts- och resursjämförelse.
5. Hygien: inga ursprungliga spårade filer raderas. Befintliga byggfiler ersätts på samma sökväg av installeraren. Legacy Custom GPT-validator, Chat-validator för äldre layout, build_direct, assess_release_readiness, resume_project och recommend_next_step behålls som historiska verktyg; aktiva gates finns i README och CI. Historiska release- och plandokument bevaras. Knowledge/runtime-resources är avsiktliga byte-identiska projektioner för Claude Projects, vars kanoniska builder inte har Skill-assets; lint varnar för dubletter och policyfiler. Dessa är referensmaterial, aldrig en andra auktoritativ beteendekälla. Paritetskontrollen upptäcker drift.
6. Slutverifiering: strukturell kontroll, unit tests, eval-schema och modellrobusthetskontrakt, reproducerbar byggning. Evalfall är inte körda med språkmodeller. Verklig host-acceptans och remote CI återstår.
