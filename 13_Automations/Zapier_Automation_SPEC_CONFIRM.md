# Zapier Automation — SPEC CONFIRMED BY USER
Trigger: Google Sheets (New Row)
Action: Instagram Post (where officially supported via Zapier)
Status: SPEC COMPLETE — EXECUTION BLOCKED BY AUTH / TOOL VERIFICATION

WORKFLOW (A → G simplified for this request):
TRIGGER: Google Sheets — New Row in CONTENT_CALENDAR / CONTENT_LIBRARY sheet
  → CLIENT_ID (e.g., CLIENT-001)
  → CONTENT_ID (e.g., CONTENT-001)
  → PLATFORM (Instagram / Facebook / LinkedIn / YouTube)
  → IMAGE_PROMPT (from Gemini reasoning)
  → CAPTION (from Gemini reasoning)
  → STATUS (DRAFT → APPROVED → PUBLISHED)
  → APPROVAL_FLAG (PENDING / APPROVED / REVISION)

AI / REASONING STEPS (Gemini / Current Model):
1. Read new row fields.
2. Classify content type (Educational / Promotional / Authority / Engagement / Lead-gen).
3. Verify brand voice from CLIENT memory (CLIENT-001 brand notes — see Agency folder).
4. Generate / refine caption (if needed) → output saved to sheet.
5. Generate image prompt if media required → prompt saved.
6. Send to approval if STATUS = DRAFT.
7. On APPROVED → proceed to scheduling/posting.

MEDIA GENERATION (VERIFIED ONLY ON TOOL CONFIRMATION — NOT CLAIMED NOW):
- Image prompt → image-generation tool (FAL/deepinfra) — RETRY NEEDED.
- Video prompt → video-generation tool — RETRY NEEDED.
- If tool confirms output → save file URL → attach to Sheet / Drive.
- If fails → record error in Worklog; do NOT claim success.

APPROVAL GATE (MANDATORY — per user's rules):
DRAFT → INTERNAL REVIEW → CLIENT REVIEW → APPROVED
Only if APPROVAL_FLAG = APPROVED proceed to publish.
If REVISION REQUESTED → update → review → approve.

POSTING (ZAPIER / SOCIAL — ONLY IF OFFICIALLY SUPPORTED):
If Instagram integration verified via Zapier:
- Prepare: caption + media URL + hashtags + first comment (if supported) + CTA.
- Schedule / Publish → record post URL/ID in Sheet.
- Update Content status → PUBLISHED.
If Instagram not available / not authorized → mark UNSUPPORTED; do not invent post.

FOLLOW-UP (COMMENT / DM / LEAD):
After publish:
- Monitor comments (if supported by platform + Zapier).
- Gemini classify → reply if appropriate.
- Lead detection from comments/DMs → create lead row (Sheet: LEADS).
- Follow-up task → Calendar event.

WORKLOG UPDATE (REQUIRED):
Each step must log: DATE / CLIENT / CONTENT_ID / SERVICE / ACTION / STATUS / INPUT / OUTPUT / RESULT / ERROR / NEXT.
No passwords / tokens / secrets in this file.

CONFIRMED BY USER:
"Google Sheets new row → Instagram post" — YES / CONFIRMED.

OUTSTANDING BEFORE EXECUTION:
1. Google OAuth for Drive/Sheets/Gmail/Calendar (user approved Zapier Google; need confirmation which exact services).
2. Instagram / Facebook / YouTube / LinkedIn OAuth via Zapier (need user approval per platform).
3. Image/video tool direct verification (try call; if fails, record error).
4. Zapier action list verified (current endpoint 406 — needs correct connection or direct Zapier auth).
5. Brand memory configured for CLIENT-001.

SECURITY CHECK: No credentials in this spec.
