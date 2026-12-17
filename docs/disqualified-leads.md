# Disqualified inbound leads

Every inbound lead (website form or visit) that an SDR, BDR, AE or Arushi disqualified, with the reason, so we can see
patterns (vendors, spam, students, wrong country) and keep them out of the counts. IDs and company names only: no
person names or emails. Kept up to date by the hourly run (step E: inputs from #inbound-leads) and checked at the end of each day.

On disqualifying: contact Lead Status → Not Qualified (overwrite only New / No Two-Way Contact / empty); company Account
Status → Disqualified only if empty, New or Inbound and there is no open deal; add a short note on the contact.

| Date | Source | Company (HubSpot ID) | Contact ID | Disqualified by | Reason | Where |
|---|---|---|---|---|---|---|
| 2026-12-15 | Demo request | JourneyHR (480616194272) | 941818061028 | Arushi | Vendor: HR consultancy (~22 staff), not a hiring buyer | Arushi in Claude Code session; company Account Status → Disqualified, note 561530109129; no post needed in Breeze thread beyond earlier note to Matthew |
| 2026-11-18 | Demo request | Streamlinex Tech (463739813107) | 903565178089 | Evan | Vendor: used Request a Demo to pitch their own company | #inbound-leads thread on the 16 Nov round-robin post; company Account Status → Disqualified, note 548092921044 |
| 2026-11-18 | Demo request | Melotto Group (470067755228) | 929295765740 | Arushi | Vendor: small US writing/research consultancy, no ATS or live roles | Arushi's DM to Claude; held post cancelled |
| 2026-11-17 | Demo request | digitalstackinsider.com (no company) | 928411740392 | Matthew | Vendor/media site, US number; selling data lists | HubSpot (Not Qualified at 15:37); #inbound-leads thread on the HubSpot round-robin post |
| 2026-11-17 | Form (Field Sales) | company 463730800886 | 898512666832 | Nikita, Arushi | Blacklisted spam address | #inbound-leads thread on the 16 Nov round-robin post |

Earlier form flags (vendors, spam, typo domains) set before 17 Nov live in `FORM_FLAGS` in `api/data.js`; every new disqualification is added there too so it drops out of dashboard counts.
| 2026-11-24 | Audit unlock | Wellcome Sanger Institute (380258652381) | 913785055433 | James | Not worth pursuing (company already Disqualified by James with a note) | #inbound-leads thread on the 16 Nov round-robin post (reply after nudge 1795521016.548659); contact Lead Status → Not Qualified, contact note 552670797001 |
| 2026-11-25 | Demo request | qzen-ai.com (473592026320) | 937623203052 | James | Not a fit (Indian software firm; company marked Disqualified with notes) | #inbound-leads message 25 Nov 16:11 UTC (missed by the hourly run, picked up 27 Nov after James flagged it); contact Lead Status → Not Qualified, contact note 553744192756 |
| 2026-12-09 | Demo request | Social4You, socialforyou.pl (478411016406) | 949608031436 | James | Vendor: Polish social-media / paid-ads agency, not a hiring employer (same submitter as 6 Oct) | #inbound-leads thread on the Breeze round-robin post (1796807394.669979); contact already Not Qualified by James; company Account Status → Disqualified; contact note 558074015982; held vendor-note post cancelled |
| 2026-12-17 | Demo request | SpecSEO, specseo.pl (481497059527) | 955957758181 | Evan | Vendor: Polish SEO agency, same sender as MaxSEO (891926111481) under a new domain | #inbound-leads 16 Dec EOD round-up thread (Evan's reply 17 Dec); company already Disqualified by Evan; contact Lead Status → Not Qualified, contact note 562081260781 |
| 2026-12-17 | Demo request | Melotto Group (470067755228) | 954766605513 | Evan | Vendor: repeat demo request, company already disqualified 18 Nov | #inbound-leads 16 Dec EOD round-up thread (Evan's reply 17 Dec); company already Disqualified; contact Lead Status → Not Qualified, contact note 561946340540; held post cancelled |
