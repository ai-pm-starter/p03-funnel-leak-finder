# LinkedIn post draft (P3-10)

Draft for the PM to edit and publish. Attach `docs/images/demo.gif` (or `app-leaks.png`).

---

Dashboards tell you conversion is low. They don't tell you where people leave, who leaves, or what to test.

So I built Funnel Leak Finder, project 3 of my AI PM portfolio. It runs on Google's public GA4 data from their own merchandise store: 360k sessions, $362k in revenue.

It works in two steps:
📊 Statistics find the leaks. Every segment (device, country, channel, new vs returning) is compared at every funnel step against the rest of the shop, tested for significance, and sized in lost revenue.
🤖 AI explains them. Gemini gets only the top 5 leaks and writes the likely causes, what to check this week, and an A/B test for each one.

Biggest leak: new visitors at checkout. Only 43.9% reach payment info, against 81.7% for everyone else. That's up to $104.6k lost. The brief suggests testing a prominent guest checkout.

How I tested it:
✅ I planted 5 fake leaks in copies of the data. It found all 5, and ranked 4 of them first among the new ones.
✅ 0 made-up numbers across 11 AI briefs. A checker verifies every number against the data.
❌ Brief quality scored 3.9/5 against my bar of 4. The causes got specific; the experiments are still too generic. That's the next iteration.

The eval found 2 real bugs that a nice-looking demo would have hidden.

Live demo (€0 stack): https://funnel-leak-finder.streamlit.app/
Code, PRD, evals and decisions: https://github.com/ai-pm-starter/p03-funnel-leak-finder

#ProductManagement #AI #Ecommerce #ConversionRateOptimization
