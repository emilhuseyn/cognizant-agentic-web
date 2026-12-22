# Video: Maintainer Desk (under 2 minutes)

What the challenge asks (overview page and the 17 Dec office-hour FAQ, checked 23 Dec 2026):

- under 2 minutes; judges stop watching at 2:00;
- the real site running in a browser, and Emil explaining it in his own voice ("not AI generated");
- English, or another language with English subtitles (FAQ: "Can I narrate in another language? Yes,
  if you add English subtitles.");
- waiting screens may be sped up if the video says so;
- uploaded to YouTube as **Public**, and the link goes in the Devpost form;
- no third-party music or logos.

Emil records once, with his voice. The editing afterwards (speeding up the waits, the "sped up" label,
the subtitles, cutting to under 2:00) is done for him.

## 1. Before recording (5 minutes)

1. Open Chrome or Edge. Close other tabs. Hide the bookmarks bar (Ctrl+Shift+B). Zoom 110% (Ctrl and +).
2. Open these four tabs, in this order:
   - https://emilhuseyn.github.io/cognizant-agentic-web/
   - https://lanternmd-desk.vercel.app/
   - https://emilhuseyn.github.io/cognizant-agentic-web/kit.html
   - https://emilhuseyn.github.io/cognizant-agentic-web/checks.html
3. In the first tab, scroll to **Ask the Triage Desk**, open **AI model settings**, paste your Otari key
   (otari.ai, API keys), press **Save and start**. The page reloads. Close the settings panel, so the
   key field is never on screen.
4. Scroll back to the top of the first tab.

## 2. Recording (Windows 11, screen and microphone)

1. Press **Win + Shift + R**. The screen dims.
2. Drag a box around the browser window.
3. In the small bar at the top, turn the **microphone on** (system sound can stay off).
4. Press **Start**. After the 3-second count, follow the scenes below.
5. Press the red **Stop** button in the bar. The recording opens; press **Ctrl + S** to save it.
   It goes to `Videos\Screen Recordings`.

If Win + Shift + R does nothing: press **Win + Alt + R** to start and stop (Xbox Game Bar; turn the
microphone on with **Win + Alt + M**). Then the file is in `Videos\Captures`.

Then send one word, "hazırdır", with the file name. Nothing else is needed.

Tips: speak slowly. When the assistant is thinking, stay quiet and just wait: those parts get sped up.
A mistake is fine: pause two seconds and say the sentence again; the bad take gets cut.

## 3. Scenes

Say either the English lines or the Azerbaijani lines (section 4), not both. With Azerbaijani, the
English lines become the subtitles.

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

## 4. Azerbaijani lines (if you prefer to speak Azerbaijani)

| # | De (Azərbaycanca) |
|---|---|
| 1 | Hər skaner xəbərdarlığı bir sual doğurur. Bu boşluq mənim tətbiqimə həqiqətən təsir edirmi? Mən Emiləm, proqram təminatı tədarük zəncirinin təhlükəsizliyini öyrənirəm. Bu, Maintainer Desk-dir. |
| 2 | Bu, Triage Desk-dir. Asılılıq fayllarımı oxuyur. OSV.dev hər versiyaya hansı xəbərdarlıqların aid olduğunu deyir. Bu paketlərdən ikisinin baxıcılar masası var. |
| 3 | Bir xəbərdarlıq barədə sadə dildə soruşuram. |
| 4 | Köməkçi paketin baxıcılarından soruşmaq istəyir. Onların masası başqa saytdır. Ona görə brauzer əvvəlcə məndən icazə istəyir və nə göndərəcəyini göstərir. |
| 5 | (heç nə demə) |
| 6 | Masanın agentləri burada, mənim brauzerimdə, mənim açarımla işləyir. Masanın serveri yoxdur və açarımı heç vaxt görmür. Cavab: təsir etmir, çünki html bağlıdır. |
| 7 | Köməkçi yalnız qərar təklif edir. Mən təsdiq etməsəm, heç nə yazılmır. |
| 8 | Qərarlarım OpenVEX faylı kimi yüklənir. Təhlükəsizlik alətləri bu faylı artıq oxuyur. |
| 9 | Baxıcılar üçün masa budur. Hər xəbərdarlıq nə vaxt həqiqətən aid olduğunu deyir. Desk Kit bir JSON faylından masa qurur. |
| 10 | Hər tərəfdaş əlaqəsi mənim icazəmi tələb edir və bu spesifikasiya yoxlamaları canlı işləyir. Maintainer Desk: cavab verən təhlükəsizlik xəbərdarlıqları. |

## 5. After recording (done for Emil)

- Speed up the waiting parts and label them "sped up", cut retakes, keep the result under 2:00.
- Add English subtitles: burned into the video, plus an `.srt` file for YouTube, so the transcript is
  searchable (the FAQ says judges search video transcripts).
- Hand back one MP4 and one `.srt`. Uploading to YouTube as Public is Emil's click.
