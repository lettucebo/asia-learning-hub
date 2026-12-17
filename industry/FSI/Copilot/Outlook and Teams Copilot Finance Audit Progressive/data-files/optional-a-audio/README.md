# Optional A meeting audio

Generate repeatable Microsoft Teams Live Transcription and Intelligent Recap
audio for the Meridian 18 Dec 2026 Pre-Close Credit Committee. All people and
credit positions in the recording are fictional training data.

## Prerequisites

- Python 3.11+ with `uv`
- `ffmpeg` and `ffprobe` on `PATH`
- Windows Microsoft Edge; the CDX tenant must allow Teams recording,
  transcription and the applicable Copilot features
- Network access for Edge TTS during generation
- Select the **exact spoken language** in Facilitator and Live Transcription.
  For the bundled English tracks and English script, select **English**.
  A mismatch between the selected language and the actual spoken language
  prevents AI notes from generating.

## Generate once

From this directory:

```powershell
uv run python .\generate_meeting_audio.py
```

The ignored `output\` directory receives `live-90s.mp3`,
`live-90s.wav`, `recap-5m30s.mp3` and `recap-5m30s.wav`.
Each `.mp3` starts with one second of silence for phone or VB-Cable playback.
Each `.wav` is 48 kHz, mono, 16-bit PCM and has a 30-second lead-in for Edge
fake audio capture.

Inspect duration without downloading a voice:

```powershell
uv run python .\generate_meeting_audio.py --dry-run
```

## Daily fresh-CDX scheduled-meeting pre-record

For the Phase 2 & Phase 3 solo runs, use `recap-5m30s.wav` with Route A or
`recap-5m30s.mp3` with Route B in a fresh organizer-only **scheduled Teams
meeting**:

1. In **Meeting options**, set **Allow Copilot and Facilitator = During and
   after the meeting**, turn **Facilitator = On**, and set the spoken language
   to the exact language actually spoken. For these bundled English tracks,
   select **English**. Save the meeting.
2. Keep one pre-processed same-tenant Recap and pre-generated Word minutes
   ready from pre-session prep. Cloud Recap processing and `@Facilitator` Word
   document generation can take several minutes.
3. After joining, start **Recording** and **Live Transcription**. Because only
   the organizer joins during solo playback, Facilitator's privacy rules
   prevent it from automatically extracting the invite/notes agenda. Seed
   the 4-topic, 6-minute agenda in meeting chat:

   ```text
   @Facilitator, here's the agenda: 1) Covenants & ER-01 (1.5 min); 2) Top 5 Exceptions & ER-02/03/05 (1.5 min); 3) Collateral ER-04 & ERP ER-06 (1.5 min); 4) Bridge Boundary & Next Actions (1.5 min).
   ```

### Route A — Edge fake-audio window (no audio driver)

1. From `data-files\optional-a-audio\`, launch Edge first:

   ```powershell
   .\Start-TeamsAudioWindow.ps1 -AudioFile .\output\recap-5m30s.wav
   ```

2. Sign in and join the scheduled meeting **from that Edge window** with the
   camera OFF.
3. Within the 30-second lead-in, start **Recording** and **Live Transcription**,
   then seed the agenda above in meeting chat; do not pause.
   Keep Recording and Live Transcription enabled together for the full Recap
   experience.
4. Verify **Meeting opening cue** and **Meeting closing cue** appear in order
   in Live Transcription. Keep the actual meeting at five minutes or more, then
   leave and delete `%TEMP%\teams-audio-demo\` after closing Edge.

### Route B — Phone / second device (or optional VB-Cable)

1. Join the scheduled meeting in your regular Teams client. Do **not** run
   `Start-TeamsAudioWindow.ps1`.
2. Set Teams **Noise suppression** to **Low** or **Off** for external
   speaker/microphone playback, then start **Recording** and **Live
   Transcription** and seed the agenda above in meeting chat.
3. Play `.\output\recap-5m30s.mp3` into the microphone, or route it through
   optional VB-Cable. Keep the actual meeting at five minutes or more, then
   leave.

### Both routes

Open Recap after cloud processing finishes, then manually compare owners,
dates and ER states with the SharePoint `Evidence Request Tracker`.

## Quick Meet now fallback — private Meeting Copilot only

Use `live-90s.mp3` or `live-90s.wav` only for a quick **private Meeting Copilot**
1-minute fallback: start `Meet now`, enable Live Transcription, then play
`live-90s.mp3` / `live-90s.wav` (or read the 1-minute Meridian pre-close story
in `../../instructor-guide.md`). The `.mp3` begins after one
second so Teams can stabilize its microphone connection. `Meet now` does not
support Facilitator, and `live-90s` lasts 90 seconds, below the 5-minute
minimum required for the Intelligent Recap AI summary (AI notes and follow-up
tasks). Do not claim that `Meet now` can never support a transcript-based
Intelligent Recap; the short demo fallback itself is not long enough for the
AI summary.

**Zero-tool full-length solo fallback:** for a read-aloud route with no TTS or
Edge scripts, create an organizer-only scheduled Teams meeting, enable
Facilitator plus Recording and Live Transcription, and read all 4 blocks of
the Route 1 script aloud over **5.5–6 minutes**. State each speaker name and
role prefix before the dialogue. Select **English** for this English script.
This avoids the tools and synthetic audio while keeping the meeting long enough
for the 5-minute AI-summary requirement.

When playing the `.mp3` from a phone or speaker into the laptop microphone,
set Teams **Noise suppression** to **Low** or **Off**.

## Platform limits

- Microsoft Graph exposes meeting recording and transcript content as
  [read-only callRecording data](https://learn.microsoft.com/en-us/graph/api/resources/callrecording?view=graph-rest-1.0)
  and [read-only callTranscript data](https://learn.microsoft.com/graph/api/resources/calltranscript?view=graph-rest-beta).
  These Graph resources are not an upload or CDX-seeding interface.
- The Intelligent Recap **AI summary** (AI notes and follow-up tasks) requires
  a transcribed meeting in a supported language lasting 5 minutes or longer;
  see
  [Recap in Microsoft Teams](https://support.microsoft.com/en-us/teams/meetings/recap-in-microsoft-teams).
- Keep Recording + Live Transcription enabled together in this demo for the
  full Recap experience: video playback, Speakers timeline bars, Topics &
  Chapters, and Video recap (at least 10 minutes recorded and transcribed).
- Personalized name-mention (`@`) markers depend on a spoken name in the
  transcript matching an attendee's Teams display name and require recording
  or transcription. **Speakers** timeline bars distinguish actual separate
  Teams participants.
- Single-mic synthetic audio means all five voices enter through one
  microphone. Teams **Speakers** timeline markers and personalized `@` mention
  markers therefore do not distinguish role or speaker; Route 2 appears under
  one Teams speaker. Route 1 with real multi-person accounts shows distinct
  **Speakers** bars and matching participant display-name `@` markers. In solo
  mode, spoken name and role cues drive the AI notes and follow-up tasks.
- Live Meeting Copilot during the meeting, the automatic post-meeting **AI
  summary** containing notes and follow-up tasks, interactive prompts in the
  Recap **Copilot** pane, and the manual SharePoint `Evidence Request Tracker`
  are distinct surfaces. Summaries or prompts may omit or misclassify a task;
  the tracker and cited source evidence remain the manual ground truth,
  especially for ER-01's conflicting timestamps and the Unassigned ER-04/ER-05
  items.

## Roadmap

Track [issue #5](https://github.com/lettucebo/asia-learning-hub/issues/5) for
a future Microsoft Foundry / MAI-Voice TTS provider and dynamic 6-, 10- and
30-minute durations. This generator deliberately keeps provider
selection small and uses Edge TTS only.
