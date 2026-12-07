# Account Status nudges log

Companies with an upcoming booked meeting whose Account Status isn't "Meeting Booked". The SDR is DM'd; HubSpot isn't changed.

| Date (UTC) | Company | Meeting | Status at the time | DM'd | Slack ts | Outcome |
|---|---|---|---|---|---|---|
| 2026-11-10 10:10 | Bill's Restaurants (425746880742) | Intro Chat, 2 Feb 2027 with Felix | In Progress (SDR actively working) | Evan | 1794305418.248059 | resolved: Open Opportunity at 10:11 |
| 2026-11-10 10:10 | University of Arts London (176818194663) | Intro, 18 Nov 2026 with Jason | Inbound | James | 1794305420.613339 | resolved: Meeting Booked at 10:10 |
| 2026-11-10 10:10 | Boots (459393335503) | Candidate Experience Discussion, 10 Nov with Jason | In Progress (SDR actively working) | nobody (no SDR Owner, meeting created by Jason) | — | resolved: set to Open Opportunity by Claude (Arushi approved, 10 Nov). Existing customer with 2 open deals owned by Jason |
| 2026-11-12 09:10 | FIFA (448944047302) | "Felix x Mark", 18 Nov 2026 with Felix (created 11 Nov) | empty | nobody (no SDR Owner, meeting created by Felix; no deal) | — | Arushi (13 Nov): Felix's meeting, so it's in Felix's pod. SDR Owner set to Matthew Meehan (it was empty). The next run in hours DMs Matthew to set the status to Meeting Booked |

Notes from the first sweep (10 Nov):
- No7 Beauty (463734423771) is linked to the Boots meeting. It was auto-created on 9 Nov and has no status; not nudged.
- The Crick Institute demo (25 Nov) has no company associated in HubSpot.
- All other prospect meetings were already Meeting Booked or Open Opportunity.
| 2026-11-13 09:07 | FIFA (448944047302) | "Felix x Mark", 18 Nov with Felix | empty | Matthew (pod SDR) | 1794560847.792979 | resolved: Open Opportunity, deal created 09:36 |
| 2026-11-23 12:13 | Island Healthcare (472348594364) | Demo, 2 Dec 2026 with Felix (meeting 551423872195, Felix's own) | empty | Matthew (pod SDR) | 1795435741.192539 | resolved: Open Opportunity (deal created 24 Nov) |
| 2026-11-25 14:10 | JD Sports Fashion (6441410038) | "Felix x Kayley", 26 Nov 2026 15:15 UK with Felix (meeting 553191892209, Felix's own) | In Progress (SDR actively working) | Matthew (pod SDR) | 1795615908.635499 | resolved: set to Meeting Booked by Arushi's request, 7 Dec 05:38 UTC |
| 2026-12-01 12:08 | Certitude (465303647460) | "Certitude x inploi | Intro", 21 Jan 2027 with Jason (meeting 554498327756, Jason's own; no deal yet) | In Progress (SDR actively working) | ~~Nikita~~ WRONG RECIPIENT → James (SDR Owner + #grwth booker) | Nikita 1796126920.452959 + reminder 1796375226.314529; correction to Nikita 1796378046.678939; James D0C3HPMJK38 1796378047.109449 (4 Dec 10:07) | WITHDRAWN: deal 551714418890 created 09:54 UTC (Jason AE); workflow set company to Open Opportunity. James told to ignore (1796384562.891539, 11:42 UTC). Note: the 10:07 nudge went out ~1 min after the deal existed. Never nudge when an open deal exists. |
| 2026-12-01 17:08 | Manchester City Council (422512018649) | "inploi x MCC", 3 Dec 2026 09:30 UK with Felix (meeting 554723749055, Felix's own; no deal) | New | Matthew (pod SDR; no SDR Owner set) | 1796144907.215519 | resolved: set to Meeting Booked by Arushi's request, 7 Dec 05:38 UTC |
