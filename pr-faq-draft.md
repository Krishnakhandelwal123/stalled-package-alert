# Proactive Stalled-Package Alert — PR/FAQ

## Press release

**Amazon tells shoppers when a package has gone quiet**

**SEATTLE, 17 December 2026** — Amazon today launched Proactive Stalled-Package Alert for customers whose package tracking has not updated for at least 48 hours. When a package is not already marked late, Amazon sends a plain-language status so the customer knows the shipment has stalled, and includes a revised delivery estimate only when reliable information is available.

Shoppers in this situation cannot tell a delay from a lost package. They refresh tracking and may contact support because the page has stopped changing. Public UK research describes the same gap: 68% of consumers surveyed by Ofcom in 2025 had experienced a delivery-related issue; in IMRG’s 2023 consumer survey, 88.3% wanted information about delivery progress, and 83.8% said advance warning of delivery problems or delays was important.

Proactive Stalled-Package Alert watches for a simple condition: no new tracking scan for 48 hours or more, and the package is not already marked late. The 48-hour mark is the launch threshold, chosen to speak up before silence drags on and to avoid alerting on an ordinary gap between scans. The message states that tracking has paused, what that means, and what the customer can expect next. A new estimate appears only when the available information supports one. The alert does not guarantee a delivery date.

> “I kept opening tracking because nothing had moved for two days. The alert told me the package had stalled and what to expect next, so I could stop guessing.” — *Illustrative customer*

The update appears on the order tracking page and, where the customer already receives order messages, in that same channel.

## Customer FAQs

**What does this alert mean?**
Tracking for your package has had no new scan for at least 48 hours, and the package was not already marked late. The alert explains the pause. It does not mean the package is confirmed lost, and it does not guarantee a delivery date.

**Will I get a new delivery date?**
You will see a revised estimate only when reliable information is available. If it is not, you still receive a clear status and what to expect next.

**What should I do after I receive it?**
Read the status on your tracking page. You do not need to contact support only because a scan is missing. Contact support if the alert asks you to, or if the package still has not moved after the time described in the alert.

## Internal FAQs

**Amazon already sends some delay notices. What is different here?**
Current delay notices apply once a shipment is already identified as late. This alert covers a different moment: no tracking scan for at least 48 hours, on a package that is not already marked late. The 48-hour bar is a proposed design threshold for that silent gap. The alert adds a status the customer can act on, with a revised estimate only when the information supports one. It does not replace existing late notices, and it does not claim fewer support contacts until that outcome is measured.

**What can this release actually detect?**
Detection uses synthetic tracking events only. The release decides whether a package meets the 48-hour rule and is not already marked late, then which status to show. It does not read live carrier feeds or change how packages move.

**How should we judge the first version?**
Judge whether the stalled status is accurate on synthetic events and whether a revised estimate appears only when the inputs support it. Keep 48 hours configurable so the threshold can be tested. Treat any change in support contacts as something to measure later, not as a result this release has shown.
