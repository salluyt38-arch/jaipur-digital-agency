# Zapier Automation Spec — Harmes Social Media Agency
Status: DESIGNED / PENDING ZAPIER AUTH + GOOGLE AUTH
Worklog: C:\Users\pc\Agency\14_Worklog\Harmes_Social_Media_Agency_Worklog

== ZAP A — CONTENT CREATION ==
Trigger: Google Sheets — New Row (CLIENT-001 / CONTENT-001)
Action 1: Webhook / Gemini reasoning → Content brief (prompt saved)
Action 2: Image Gen (FAL/deepinfra — NOT CONFIRMED via direct call; retry needed)
Action 3: Save to Google Drive / Sheets — Client folder / Content Library
Action 4: Approval task created
Action 5: Worklog updated
Fields: CLIENT_ID, CONTENT_ID, PLATFORM, IMAGE_PROMPT, STATUS=DRAFT

== ZAP B — APPROVED CONTENT ==
Trigger: Google Sheets — Status changed to APPROVED
Action 1: Prepare platform-specific caption/media (IG / FB / YT / LI)
Action 2: Schedule / Post via Zapier Social (ONLY if officially supported)
Action 3: Update status → PUBLISHED
Action 4: Worklog
Note: Posting not verified — requires confirmed social platform connection.

== ZAP C — NEW COMMENT ==
Trigger: Instagram / Facebook / LinkedIn / YouTube — New Comment (if supported)
Action 1: Gemini classification (POSITIVE / NEGATIVE / QUESTION / PRICING / LEAD / SPAM / HUMAN HANDOFF)
Action 2: Generate reply (if not HUMAN HANDOFF / COMPLAINT)
Action 3: Reply (ONLY if officially supported by integration)
Action 4: Lead detection → Google Sheets / CRM
Action 5: Worklog
Note: Comment monitoring not verified — platform OAuth required.

== ZAP D — NEW DM ==
Trigger: Instagram / Facebook — New DM (if supported)
Action 1: Gemini classify (GENERAL / PRODUCT / SERVICE / PRICING / LEAD / SUPPORT / COMPLAINT / SPAM / HUMAN HANDOFF)
Action 2: Draft reply using brand memory
Action 3: Send reply (ONLY if officially supported)
Action 4: Lead qualification → Create/update lead record (Sheet)
Action 5: Worklog
Note: DM automation unsupported until official connection verified.

== ZAP E — NEW LEAD ==
Trigger: Google Sheets — New qualified lead row OR DM classification = LEAD
Action 1: Create/update Lead record (Client sheet)
Action 2: Gmail notification (agency / client)
Action 3: Calendar follow-up event
Action 4: Worklog

== ZAP F — PUBLISHED POST ==
Trigger: Zapier — Post published (if platform reports back)
Action 1: Save post URL / ID to Content record
Action 2: Update analytics tracking (if supported)
Action 3: Worklog
Note: Analytics collection unsupported until data source verified.

== ZAP G — MONTHLY REPORT ==
Trigger: Calendar — Month end OR manual
Action 1: Collect available analytics (only real data)
Action 2: Gemini analyzes performance
Action 3: Generate report (Doc / PDF)
Action 4: Save to Drive / Send Gmail / Worklog
Note: Report not fabricated; depends on actual analytics connections.

== SECURITY NOTE ==
No API keys / tokens / passwords in this file.
All auth requires official OAuth / user approval.
No claim made that any Zap has executed without tool confirmation.

== NEXT STEP TO EXECUTE ==
User must provide: (a) exact trigger + action for first Zap, (b) confirm which Google services authorized, (c) confirm image/video tool direct call availability.
Once confirmed: build and test in order (A → G).
