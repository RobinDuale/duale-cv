#!/bin/bash
# IndexNow — notifie Bing et Yandex de toutes les pages du site
# Usage : bash indexnow-ping.sh
# A lancer depuis Git Bash après chaque git push

KEY="A8A911547D7C17BDDBE856B293F83A46"
HOST="cv-robin.duale.fr"

PAYLOAD="{
    \"host\": \"${HOST}\",
    \"key\": \"${KEY}\",
    \"keyLocation\": \"https://${HOST}/${KEY}.txt\",
    \"urlList\": [
      \"https://${HOST}/\",
      \"https://${HOST}/fr/\",
      \"https://${HOST}/en/\",
      \"https://${HOST}/fr/a-propos.html\",
      \"https://${HOST}/fr/parcours.html\",
      \"https://${HOST}/fr/temoignages.html\",
      \"https://${HOST}/fr/contact.html\",
      \"https://${HOST}/fr/perspectives/\",
      \"https://${HOST}/fr/perspectives/ia-accelerateur-organisationnel.html\",
      \"https://${HOST}/fr/perspectives/avantage-competitif-humain.html\",
      \"https://${HOST}/fr/perspectives/migration-100-abonnement.html\",
      \"https://${HOST}/fr/perspectives/exit-reussi-ce-que-lacheteur-regarde-vraiment.html\",
      \"https://${HOST}/fr/perspectives/acquisition-ce-que-lacheteur-sous-estime.html\",
      \"https://${HOST}/fr/perspectives/transformer-la-pression-en-ambition.html\",
      \"https://${HOST}/en/perspectives/turning-pressure-into-ambition.html\",
      \"https://${HOST}/en/about.html\",
      \"https://${HOST}/en/track-record.html\",
      \"https://${HOST}/en/references.html\",
      \"https://${HOST}/en/contact.html\",
      \"https://${HOST}/en/perspectives/\",
      \"https://${HOST}/en/perspectives/ai-organizational-accelerator.html\",
      \"https://${HOST}/en/perspectives/competitive-edge-is-human.html\",
      \"https://${HOST}/en/perspectives/switching-to-100-percent-subscription.html\",
      \"https://${HOST}/en/perspectives/successful-exit-what-buyers-really-look-at.html\",
      \"https://${HOST}/en/perspectives/acquisition-what-buyers-almost-always-underestimate.html\",
      \"https://${HOST}/fr/faq.html\",
      \"https://${HOST}/en/faq.html\",
      \"https://${HOST}/fr/mentions-legales.html\",
      \"https://${HOST}/en/legal-notice.html\",
      \"https://${HOST}/fr/perspectives/autorite-dans-les-llms.html\",
      \"https://${HOST}/en/perspectives/llm-authority.html\",
      \"https://${HOST}/fr/perspectives/haut-de-bilan-ceo-investisseur.html\",
      \"https://${HOST}/en/perspectives/ceo-capital-structure-guide.html\",
      \"https://${HOST}/fr/perspectives/gouvernance-ia-portefeuille-actifs.html\",
      \"https://${HOST}/en/perspectives/ai-governance-asset-portfolio.html\",
      \"https://${HOST}/fr/perspectives/ia-jugement-controle-humain.html\",
      \"https://${HOST}/en/perspectives/ai-judgement-human-oversight.html\",
      \"https://${HOST}/fr/perspectives/agenda-dirigeant-priorites.html\",
      \"https://${HOST}/en/perspectives/ceo-calendar-priorities.html\",
      \"https://${HOST}/fr/ceo-transformation-croissance-b2b-saas-data.html\",
      \"https://${HOST}/en/transformation-growth-b2b-saas-data-ceo.html\",
      \"https://${HOST}/fr/filiale-francaise-groupe-europeen-global.html\",
      \"https://${HOST}/en/french-subsidiary-european-global-group.html\",
      \"https://${HOST}/fr/transformation-abonnement-saas.html\",
      \"https://${HOST}/en/saas-subscription-transformation.html\",
      \"https://${HOST}/fr/ceo-saas-lbo.html\",
      \"https://${HOST}/en/saas-ceo-lbo.html\",
      \"https://${HOST}/fr/actionnariat-actif-transformation-croissance.html\",
      \"https://${HOST}/en/active-ownership-transformation-growth.html\",
      \"https://${HOST}/fr/build-up-croissance-externe.html\",
      \"https://${HOST}/en/build-up-external-growth.html\"
    ]
  }"

echo "--- Ping Bing ---"
curl -s -X POST "https://www.bing.com/indexnow" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d "${PAYLOAD}" \
  -w "Statut HTTP Bing : %{http_code}\n"

echo "--- Ping Yandex ---"
curl -s -X POST "https://yandex.com/indexnow" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d "${PAYLOAD}" \
  -w "Statut HTTP Yandex : %{http_code}\n"

echo ""
echo "IndexNow envoyé à Bing + Yandex pour ${HOST}"
