# Proactive Stalled-Package Alert — PR/FAQ

## Press release

**Amazon tells shoppers when package tracking goes quiet**

**SEATTLE, 17 December 2026** — Online shoppers whose package tracking has stopped updating cannot tell whether the package is delayed or lost, and they now receive a Proactive Stalled-Package Alert.

Ofcom’s 2025 survey found that 68% of respondents reported an issue with any delivery operator in the previous six months. IMRG (2023) found that 88.3% wanted information about delivery progress, and 83.8% considered advance warning of delivery problems or delays important. These are published UK consumer findings, not Amazon statistics or interviews for this assignment.

The envisioned alert uses at least 48 hours without a new tracking scan as an initial configurable threshold for packages not already marked late. It balances earlier notification against unnecessary alerts and has not been validated through customer research. A missing scan means tracking has not updated, not that the package has physically stopped moving or is lost. A revised delivery estimate appears only when a reliable existing source supplies one.

> “I kept opening tracking because nothing had updated for two days. The alert told me what was known, what was still uncertain, and what I could do next, so I stopped guessing.” — *Illustrative customer quote*

## Customer FAQs

**What does this alert mean?**
At least 48 hours without a new tracking scan is known, and the package is not already marked late. Whether it is delayed or lost remains uncertain, because a missing scan does not show that it has physically stopped moving. No delivery date is guaranteed.

**Will I get a revised delivery estimate?**
Only when a reliable existing source supplies one.

**What can I do next?**
Check the latest tracking on your order, and contact support if you need help.

## Internal FAQs

**Amazon already sends some delay notices. What is different here?**
Amazon already provides delivery updates and delay notifications, including guidance to wait 48 hours past the estimated delivery date. Public help does not show a notice for at least 48 hours without a new tracking scan, so this is a proposed enhancement, not a confirmed new capability.

**What does the prototype include?**
The assignment prototype only decides alert eligibility from synthetic tracking events. It uses a configurable threshold of at least 48 hours without a new tracking scan, prevents duplicate alerts, and excludes delivered packages and packages already marked late. Out of scope: real Amazon customer data, live carrier integrations, actual notification delivery, machine-learning predictions, generated delivery estimates, and unverified claims about Amazon internal systems.

**How will the prototype be judged?**
Synthetic test cases must match those eligibility rules. Fewer tracking checks and fewer support contacts are future outcomes to measure, not achieved results.

## References

- [Ofcom (2025), Measuring user experience of parcel delivery to residential addresses](https://www.ofcom.org.uk/siteassets/resources/documents/postal-services/monitoring-reports/2024-25/measuring-user-experience-of-parcel-delivery-to-residential-addresses-2025.pdf)
- [IMRG and nShift (2023), Consumer Home Delivery Report](https://www.imrg.org/wp-content/uploads/IMRG-nShift-Consumer-Home-Delivery-Report.pdf)
- [Amazon Customer Service, Tracking your package](https://digprjsurvey.amazon.com/csad/help/node/GENAFPTNLHV7ZACW)
- [Amazon Customer Service, Late Deliveries](https://digprjsurvey.amazon.com/csad/help/node/GL669SSDXFCJ2ZA6)
