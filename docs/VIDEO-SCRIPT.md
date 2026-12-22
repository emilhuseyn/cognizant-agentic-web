# Video: Maintainer Desk (under 2 minutes)

What the challenge asks (overview page and the 17 Dec office-hour FAQ, checked 23 Dec 2026):

- under 2 minutes; judges stop watching at 2:00;
- the real site running in a browser, and Emil explaining it in his own voice ("not AI generated");
- English, or another language with English subtitles (FAQ: "Can I narrate in another language? Yes,
  if you add English subtitles.");
- waiting screens may be sped up if the video says so;
- uploaded to YouTube as **Public**, and the link goes in the Devpost form;
- no third-party music or logos.

How it is made (since 23 Dec 2026):

- **Screen footage:** recorded by the operator with Playwright on the hosted sites (video/record_scenes.py),
  with a visible pointer and real data. Scenes 1, 2, 9 and 10 are done.
- **Assistant scenes (3 to 8):** need a model key, which only Emil enters. He double-clicks
  `video\record_llm.cmd`, pastes his Otari key in the window that opens, and the script records the rest
  by itself, then deletes the browser profile that holds the key.
- **Voice:** Emil reads nine numbered lines into Sound Recorder or his phone, nothing on screen to follow
  (docs/VOICE-LINES.md).
- **Editing:** video/assemble.py places each line on its scene, speeds up and labels the model waits,
  burns in English subtitles, writes an `.srt` for YouTube, and keeps the video under 2:00.
- **Upload:** Emil uploads the MP4 to YouTube as Public and adds the `.srt`; that click is his.

The scene table below is the shot list the recorders follow.

## 3. Scenes

The narration for each scene is line n of docs/VOICE-LINES.md (scene 5 is silent, so scenes 6 to 10
use lines 5 to 9).

| # | Time after editing | On screen (what you do) | Say (English) |
|---|---|---|---|
| 1 | 0:00-0:12 | Tab 1, top of the page. | Every scanner alert raises one question. Does this bug really affect my app? I'm Emil, I study software supply chain security. This is Maintainer Desk. |
| 2 | 0:12-0:28 | Scroll slowly to the Findings table. Point the mouse at a purple "maintainers" tag. | This is the Triage Desk. It reads my dependency files. OSV.dev says which advisories hit each version. Two of these packages have a maintainer desk. |
| 3 | 0:28-0:42 | Scroll to **Ask the Triage Desk**. Type: `We render lanternmd only from our own authors' posts, with html left off. Does LANTERN-2026-0001 apply to us?` and press Enter. | I ask about one advisory, in plain words. |
| 4 | (sped up) | Wait. A card appears: "Contact lanternmd maintainers?" Point at it. | The assistant wants to ask the package's maintainers. Their desk is another website. So my browser asks me first, and shows what it will send. |
| 5 | (sped up) | Press **Allow**. Wait quietly until the answer appears. | (say nothing) |
| 6 | 0:55-1:10 | Scroll through the answer. | The desk's agents run here, in my browser, with my own key. The desk has no server and never sees my key. The answer: not affected, because html is off. |
| 7 | 1:10-1:22 | Type: `Record that decision.` Press Enter, wait (if the card appears again, press **Allow** and wait quietly). Scroll up to **Proposed decisions**, press **Apply this decision**. | The assistant only proposes a decision. Nothing is saved until I apply it. |
| 8 | 1:22-1:30 | In **Decisions**, type a name in Author, press **Download OpenVEX**. | My decisions download as OpenVEX, a file security tools already read. |
| 9 | 1:30-1:42 | Tab 2 (lanternmd desk), scroll a little. Then tab 3 (Desk Kit). | For maintainers, this is the desk. Each advisory says when it really applies. The Desk Kit builds a desk from one JSON file. |
| 10 | 1:42-1:52 | Tab 4 (Spec Checks), all PASS. | Every partner contact needs my approval, and these spec checks run live. Maintainer Desk: security advisories that answer back. |

About 190 words: under 2 minutes at a calm pace once the waits are sped up.

## 4. Lines in Azerbaijani

See docs/VOICE-LINES.md: the same nine lines in English and in Azerbaijani, with a target length each.

## 5. After recording (done for Emil)

- Speed up the waiting parts and label them "sped up", cut retakes, keep the result under 2:00.
- Add English subtitles: burned into the video, plus an `.srt` file for YouTube, so the transcript is
  searchable (the FAQ says judges search video transcripts).
- Hand back one MP4 and one `.srt`. Uploading to YouTube as Public is Emil's click.
