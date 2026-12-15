# Reviewer, round 4 (draft-v4)
**Verdict:** NOT READY
**Must fix:**
1. Exchange rate is out of date. Draft uses Rp16,900 per USD (implied by an Oct 2026 pricing page). Bank Indonesia JISDOR was Rp18,423 per USD on Friday 11 Dec 2026 (spot Rp18,408) [Kontan, 11 Dec 2026, https://pusatdata.kontan.co.id/news/kurs-rupiah-kembali-melemah-ke-atas-rp-18400-per-dolar-as-jumat-1112]. Every Rp and USD conversion must be redone (Odoo licences and services are priced in Rp; D365, hardware, team in USD). Re-run tco_model.py at Rp18,400.
**Should fix:** none beyond the above.
