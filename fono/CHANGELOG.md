# Changelog

## 0.24.0

Runs Fono 0.24.0.

### Added

- **Experimental: ask where something is, and the assistant circles it.**
  "Where do I set the margins?" makes the assistant look at the screen,
  draw a mark with a label on it, and say one sentence: a ring on a small
  control, an outline around a field, a row or a paragraph. It only draws:
  the mark takes no clicks and you press the control yourself. It needs
  the assistant on OpenAI, Gemini or OpenRouter with their default models,
  with "look at the screen" allowed, and works on:
  - **X11 and Windows**: the window in front of you is sent. The mark goes
    away on any key or mouse button, or after 10 seconds.
  - **macOS and GNOME on Wayland**: the whole screen is sent (the main
    display on macOS), because neither lets Fono capture one window and
    find it again. macOS asks for the Screen Recording permission, GNOME
    asks once whether Fono may take screenshots. The mark goes away on the
    next question, Escape, or after 10 seconds, not on any key.
  Other Wayland desktops (KDE, sway, Hyprland), several monitors and
  Retina screens are not tested yet.
- **The assistant can look at the screen on macOS, Windows and Wayland.**
  Asking about what is on screen used to work on X11 only: macOS had no
  capture at all, Windows none, and Wayland's portal was a stub. macOS uses
  `screencapture`, Windows copies the window in front with GDI, and
  Wayland goes through the desktop portal. A password manager in front
  still blocks the screenshot, now also when it is named
  `KeePassXC.exe` or `com.bitwarden.desktop`.
- **Windows: Fono installs itself when you open it.** Double-clicking the
  downloaded `fono.exe` copies it into your user folder, adds Fono to the
  Start menu and to Settings > Apps (where you can uninstall it), sets it
  to start when you sign in, and starts it from there. No administrator
  rights and no terminal needed; `fono install` still works. Opening a
  newer download later replaces the installed copy and keeps your choice
  about starting at sign-in; an older one just starts the installed copy.
- **Fono has an app icon on Windows and macOS**, the φ mark from the
  website, in Explorer, the Start menu, Settings, Task Manager, Finder and
  the macOS permission prompts. `fono.exe` also carries its version, so
  Explorer's Properties show it. Linux's menu icon is the same mark now,
  in place of the blue microphone.
- **A new version is announced when Fono starts.** The update check at
  start-up now shows a notification, not just the tray entry.
- **Pick a wake phrase from a list.** The wake-word settings list the
  phrases Fono can download, with their license, and any model you put in
  `~/.cache/fono/models/wakeword/`. A phrase that is not downloaded yet is
  downloaded when you save. Newly hosted phrases appear without a Fono
  update.
- **See how close a sound came to waking Fono.** Each wake phrase in the
  settings has a meter under its threshold slider with the live score, the
  near misses and the times it woke, so you can set the threshold from
  what your microphone hears.
- **Fish Audio voices, with a free tier.** `fono use tts fish` speaks through
  Fish Audio's S3 Pro model in 68 languages. The default, `s3-pro-free`, costs
  nothing under Fish's fair-use limits; first audio takes 0.4 to 1.2 s. The
  paid `s3-pro` answers in about 0.17 s. The key needs the `tts:write`
  permission, which a "Classic" Fish key has.
- **See and pick every voice a provider offers.** `fono voices list --all`
  lists them with name, gender, language and id, and `--lang ro` or
  `--gender female` narrows the list. The settings page has a voice picker in
  place of the voice-id box. A provider with more than 30 voices gets a
  search box with language and gender filters; it starts on your languages,
  the non-English ones first, and each voice has a play button to hear it.
  ElevenLabs, Cartesia, Fish Audio and Deepgram lists come from your account
  and are refreshed daily; OpenAI, Gemini, Groq, Speechmatics and Deepgram's 356 Flux
  voices are built in. OpenRouter has no list and keeps the text box.
- **Use a voice by name.** `fono speak --voice Ioana`, `fono voices preview
  George`, `fono voices set <program> Alice` and the `voice` field of
  `fono.speak` take a voice's name as well as its id or a label such as
  "female 1".
- **`fono speak "Haideți la masă"`.** `fono speak` now takes the text as
  arguments, with `--voice`, `--lang` and `--out`. With no text it reads
  stdin, as `fono speak stream` does.
- **Say which language a line is in.** `fono speak --lang ro` and the
  `language` field of the `fono.speak` tool name the language of the text.
  Deepgram and Cartesia then use a voice for that language, and an
  English-only voice hands the line to the local one. Without it nothing
  changes.
- **The assistant key shows what is missing.** With no assistant set up, F8
  opens the Assistant settings with a list of what it still needs (switched
  on, a provider and its key or a local model, a voice). Before, it recorded
  your question and then failed. After you save, F8 works without a restart.
- **Microphone in the settings page**, under Overlay & Audio: choose one and
  see whether Fono hears you.
- **Fono says when it hears nothing**: a notification while you are still
  recording if no microphone is connected or it is muted, and one afterwards
  if the recording held no speech.
- History and "Ask the assistant" in the tray menu.
- One sentence at the top of System health and `fono doctor`: whether
  dictation and the assistant work.

### Changed

- **The settings voice picker is always a list** with a play button per
  voice and the number of voices above it. The search box appears only
  when there are more than 30 voices; the language and gender filters
  whenever the provider tags its voices that way.
- **Agents get voices in your language.** When your languages include one
  other than English, each agent's automatic voice is one of the provider's
  voices for that language: on Cartesia, Romanian speakers get its five
  Romanian voices instead of English ones that read Romanian with an
  English accent. Cartesia and Deepgram tag their voices by language;
  other providers are unchanged. Pinned voices and `tts.voice` are
  unchanged.
- **OpenAI cleanup and the OpenAI assistant use `gpt-6-luna`**, up from
  `gpt-5.6-luna`. Through OpenRouter, cleanup uses `openai/gpt-6-luna`. A
  config that names a model for cleanup or the assistant keeps it: clear
  `model` under `[polish.cloud]` or `[assistant.cloud]` to follow the
  default.
- **The OpenRouter assistant uses `qwen/qwen4-35b-a3b`** instead of Claude
  Haiku 5.5, and can now look at the screen. It costs about a quarter as much
  per token. A config that names a model keeps it; to keep Haiku, set
  `model = "anthropic/claude-haiku-5.5"` under `[assistant.cloud]`.
- **OpenAI chat models older than GPT-6 are no longer catered for.** A
  config that pins one for cleanup or the assistant may be refused by OpenAI.
- **OpenAI speech keeps working after January 6, 2027.** OpenAI shuts down
  `tts-1`, `tts-1-hd` and `gpt-4o-mini-tts` on that date. Fono now uses the
  replacement OpenAI names, `gpt-realtime-2.1-mini`, over the Realtime API. A
  reply starts playing about 0.6 s after a sentence is sent, while the rest is
  still being generated. The default voice is now `marin`. The new model has no
  `nova`, `fable` or `onyx`; a config that names one gets `coral`, `ballad` or
  `cedar`. A config that names a retired model uses the new one. The new model
  costs roughly twice as much per minute of speech as `tts-1`.
- **ElevenLabs speaks with Eleven v4 Turbo.** It covers 90+ languages, up
  from 70+, costs half as much per character as Eleven v3, and a reply now
  plays as it is generated: first audio after about 0.26 s, down from about
  2.5 s. For the full-quality model at the old price and about 1 s to first
  audio, set `model = "eleven_v4"` under `[tts.cloud]`.
- **Cartesia speaks with Sonic 3.6**, Cartesia's current model. It reads
  dates, times and numbers the way your region does when `general.languages`
  names one: with `"en-GB"`, "05/04/2026" is "the fifth of April", not "May
  fourth".
- **Deepgram speaks with Flux voices in 42 languages.** The default voice is
  now `flux-sienna-en`, and a reply plays as it is generated. When the
  assistant knows the reply is in another language, it uses a Flux voice of
  the same gender for that language, so Romanian is spoken by a Romanian voice
  instead of an English one. Aura voices such as `aura-2-apollo-en` still work.
  A config that holds the old default voice, Thalia, moves to Sienna; set
  `[tts].voice = "aura-2-thalia-en"` to keep Thalia.
- **A provider's new default model reaches existing configs.** The setup
  wizard wrote the default model's name into the config, for speech-to-text,
  cleanup, the assistant and the voice, so a later default never arrived. It
  now leaves `model` empty, which means "the provider's current default". A
  config that holds a provider's current default or an earlier one is read
  the same way, so on upgrade it moves to today's default. A model you chose
  yourself is kept. To stay on a specific model, set it under the matching
  `[*.cloud]` table.
- **The wake-word `sensitivity` setting is now called `threshold`.** It
  always was the score a phrase must reach, so a higher value means fewer
  wakes, the opposite of what "sensitivity" says. A config that uses
  `sensitivity` still loads and is saved as `threshold`. The settings
  slider runs from 0.2 to 0.8.
- A dictation that starts within 15 seconds of the last one, in the same
  window, gets a space in front of it.
- The tray menu groups speech recognition, cleanup, assistant and voice
  under **Services**.
- **API Keys** in the settings is now **Access for other apps**, because it
  is not where the key of your Groq or OpenAI account goes.
- The settings search knows other names for things ("shortcut", "text to
  speech", "microphone") and finds providers that are not selected.
- Languages must be codes the browser knows, such as `ro` or `pt-BR`. The
  region picks the accent of some voices; speech recognition ignores it.
- A rejected key that Fono does not use is a warning, not a failure.

### Fixed

- **Fono starts on Windows without the Visual C++ Redistributable.**
  `fono.exe` needed `VCRUNTIME140.dll`, `MSVCP140.dll` and `VCOMP140.DLL`,
  which Windows does not ship; on a PC without them it did not start. The
  C runtime is now built in (about 0.6 MB). Local transcription runs as
  fast as before. The release workflow refuses an `.exe` that imports any
  DLL outside Windows', which also catches the debug runtime an old
  development build linked (its "Debug Assertion Failed" dialogs).
- **Opening Fono while it runs opens its settings page.** A second launch
  (the Start menu shortcut, the app menu entry) used to fail with "daemon
  failed to start" and, on Windows, an error naming `journalctl`.
- **Windows notifications come from "Fono"** with its icon, not from
  "Windows PowerShell", and installing or checking the sign-in setting no
  longer flashes a console window.
- **Tools work with the assistant on Gemini.** A tool the model asked for,
  a screenshot or one of your own, was silently dropped, so it answered
  without looking or acting.
- **A model named under `[assistant.cloud]` is used.** With "look at the
  screen" allowed (the default) the name was ignored on OpenAI, Anthropic
  and Gemini, and the provider's default vision model was used instead.
- **The OpenAI assistant answers again when it may look at the screen.**
  OpenAI's current models refuse a request that offers a tool unless
  reasoning is switched off, so with screenshots allowed (the default) a turn
  was refused with an HTTP 400. Fono now switches reasoning off for them.
- **Deepgram speech no longer starts with a click.** Deepgram put a WAV header
  in front of the audio and Fono played it as sound.
- **Cartesia falls back to its English voice again when it rejects a
  language.** Cartesia changed the wording of that error, so Fono stopped
  recognising it and the sentence was not spoken.
- **The ElevenLabs voice "Female 2" works on a free key.** It was Charlotte,
  which ElevenLabs moved to its paid voice library. It is now Matilda.
- **The overlay no longer stays on SPEAKING after you cancel a reply.** Escape,
  or a second press of the assistant key, pressed just as a reply started was
  sometimes missed. The assistant then spoke the whole reply and left the
  overlay on screen until the daemon was restarted. A cancel now always stops
  the reply.
- **Speaker tagging no longer names the wrong person.** With no "test my
  voice" run saved, `threshold = "auto"` accepted about half of all clips from
  strangers, and nearly every clip of silence or background noise, as an
  enrolled speaker. `auto` now needs a score of at least 7, which accepts under
  1% of strangers and none of the silence or noise clips measured. A voice that
  scores lower stays untagged, so a short or quiet command from you is tagged
  a little less often: about 9% of 2-second clips and 2% of 4-second clips
  were left untagged in the same test. To accept more, set a lower fixed
  `[speaker].threshold`.
- **`[speaker].min_speech_secs` now does something.** The setting was read and
  then ignored. A recording with less speech than it asks for is now left
  untagged, and silence in the recording does not count as speech. The default
  drops from 3 to 2 seconds, which is a sentence of about 2.5 seconds. A short
  command such as "lights off" is no longer tagged, so with the wake word it
  is handled as an unrecognised voice: it cannot hand work to a coding agent
  unless `anyone_agents` is on. The assistant key is not affected. A config
  saved with speaker tagging on holds the old `min_speech_secs = 3.0`, which
  is now enforced as written; change it to `2.0`, or to `0` to check every
  recording.
- **A Deepgram voice chosen in settings is used.** Fono ignored it and
  always spoke with the default Deepgram voice, so every voice in the
  settings list played the same.
- **Dictated letters outside your keyboard layout are no longer lost in
  busy terminals.** On X11, letters such as Romanian "ă" or "ș" could vanish
  when typed into a terminal redrawing a heavy program ("să și" arrived as
  "s i"). Fono now keeps the extra keys mapped until typing has been idle
  for 1.5 s, then puts your keymap back as it was.
- Silence is no longer transcribed. Speech models answer silence with a
  made-up sentence, which Fono typed or sent to the assistant.
- An assistant question nobody asks (a wake word set off by the television)
  closes after 8 seconds without speech and after 60 seconds in all, also
  with auto-stop off.
- A local model chosen in the settings page downloads right away, not at the
  next start.
- An assistant question that fails soon after a failed dictation shows its
  own error.

[Fono 0.24.0 on GitHub](https://github.com/bogdanr/fono/releases/tag/v0.24.0)

## 0.23.0

Runs Fono 0.23.0.

### Added

- **The assistant can hand work to coding agents.** Ask for something that
  needs this computer, such as "turn the volume up to 100%" or "ask OpenCode
  why the tests fail", and the assistant hands the job to a coding agent and
  says it is on it. While the job runs, the tray icon is a gear instead of a
  dot. When the agent is done, Fono says its one-sentence result as soon as
  nothing else is speaking or recording, or shows it as a notification when it
  cannot be said. The conversation history lists the commands the agent ran
  and the files it read, what failed or was refused, and how to open the
  agent's session to see everything. "What did it find?" reads the report
  back, and a follow-up continues the same agent session. This works with
  OpenCode, Goose and Gemini CLI, with Claude Code and Codex through their ACP
  adapters, and with any command that speaks ACP, such as an agent on another
  machine reached over `ssh`. See `docs/coding-agents.md`.
- **Installed agents are on with no setup.** The first agent on is the
  default; say an agent's name to choose another. Switch one off in the tray
  (Coding agents → an agent → Assistant can hand it work), on the settings
  page, with `fono agent off <name>`, or with `enabled = false` under
  `[[delegate]]`. `fono agent test` checks an agent and names the step that
  failed; `fono doctor` and `fono agent list` show each agent as on, default,
  off, or not installed with the command that installs it.
- **Each voice has its own permissions.** On the Speakers page, every enrolled
  voice has Tools and Agents ticks for turns that the wake word or a satellite
  started. The assistant key is never limited.
- **`fono use stt wyoming --uri tcp://host:10300`** points speech-to-text at a
  Wyoming server. Without `--uri`, and with no server already set, the
  command now says how to give one instead of leaving dictation broken.
- **`fono assistant toggle`** starts the assistant, or ends the recording and
  runs the reply, like a tap of F8.

### Changed

- **Fono says no to every permission request an agent sends,** because nobody
  is at a screen to answer it. The report says what was refused; what an agent
  may do on its own is set in the agent itself.
- **Unrecognised voices may use tools, as before, but may not hand work to
  agents.** With voice ID off, every voice is unrecognised, so the wake word
  cannot start an agent job until you enroll your voice or allow any voice.
- **The settings page has a new look** that matches fono.page: the same type,
  colours and line icons, one container per section, and light or dark
  following the system unless you pick one. It carries its own font, Fono Sans
  (a renamed subset of Mona Sans, OFL-1.1).
- **Coding agents are checked by themselves** when you open their section on
  the settings page and when you switch one on. A tick or cross beside each
  agent replaces the Test buttons; hover it for the details.
- **Coding agents speak through Fono only when it matters:** when work you
  were waiting on is done, when they need you, or when something failed, at
  most once per turn. They used to speak on every turn. In two-way voice they
  write a question on screen before asking it aloud.
- **Speech-to-text services Fono has no client for are no longer offered:**
  AssemblyAI, Azure, Google Cloud Speech and Nemotron. The settings page, setup
  and `fono use` offered them, and choosing one stopped dictation working.
  `fono use stt` now refuses them; a config that already names one still
  loads.

### Fixed

- **JSON from other programs and the network is read safely.** Fono reads JSON
  from coding agents, Home Assistant and other MCP servers, and the settings
  page. The JSON library is updated from 1.0.149 to 1.0.157 for two advisories:
  deeply nested input could overflow the stack (RUSTSEC-2026-0650), and one
  kind of value skipped validation (RUSTSEC-2026-0649).
- **The assistant key works on GNOME 46 and older,** including Ubuntu 24.04.
  There, Fono registers its keys as GNOME custom shortcuts, and the F8
  shortcut ran an incomplete command, so it did nothing. It now runs
  `fono assistant toggle`: one press starts the recording, the next ends it.
  Fono rewrites the shortcut when it starts.
- **With the default on-device voice, each program speaks in a voice of its
  own again.** Supertonic ignored the voice a program was given, so every
  coding agent sounded the same, and `fono voices` listed Kokoro and Piper
  voices that Supertonic can't use. Programs now get one of Supertonic's 10
  speakers, and with Piper or Kokoro pinned, voices from that engine only.

[Fono 0.23.0 on GitHub](https://github.com/bogdanr/fono/releases/tag/v0.23.0)

## 0.22.0

Runs Fono 0.22.0.

### Added

- **Fono can speak through your network speakers.** Choose one under
  **Speak on** in the tray or under Voice on the settings page: a Google Nest
  Hub or other Cast device, a Google Home speaker group, a UPnP (DLNA) device
  such as an AV receiver, or an ESPHome voice satellite. Agent speech,
  assistant replies and `fono speak stream` follow the choice; a hands-free
  live conversation stays on this computer. Fono finds the speakers by
  itself; an ESPHome device needs its API encryption key. See
  `docs/network-speakers.md`.
- **Speech never gets lost on the way.** If the speaker is busy, off or
  cannot fetch the audio, the speech plays on this computer, and a desktop
  notification says why when it is a fault. Fono does not interrupt a Cast
  device that is playing something else. It cannot tell that an AV receiver
  is playing another input, and will interrupt it.
- **A speech volume for the network speaker:** the speaker's own, 30%, 50%
  or 70%, in the tray and on the settings page. Fono puts the speaker's own
  volume back afterwards.
- **Fono listens through an ESPHome voice satellite** when it spoke there
  and an agent waits for your answer. Home Assistant keeps the satellite;
  Fono borrows it for one answer. This needs a firmware change that is
  proposed for ESPHome but not merged yet; without it Fono listens on this
  computer.
- **`fono discover` also lists Cast and ESPHome devices.**

### Changed

- **The tray no longer has "Edit config".** Use **Settings…**; the config
  file is still there for options the page does not show.
- **Claude Code stays set to use Fono without asking.** Fono puts its allow
  rule back each time it starts if something removed it, and marks its tools
  read-only so plan mode does not ask either. To get the prompts back, untick
  **Coding agents → Claude Code → Use Fono without asking** in the tray.

### Fixed

- **Requests through the LLM server reach the cloud provider exactly as your
  client wrote them.** Fono used to rewrite the request on the way through,
  which sorted the keys of every JSON object: a tool whose parameters a coding
  agent declared as `oldString`, `newString` reached the model as `newString`,
  `oldString`. The request body is now forwarded byte for byte. Only `model`
  is changed, and only when the client left it out or named a model the
  provider does not offer.
- **Errors from the LLM server show their reason in OpenAI clients.** Under
  `/v1/` Fono now answers in the OpenAI error shape, so a client shows "missing
  or invalid API key" instead of a bare "Unauthorized".
- **A request over the 4 MiB limit is refused with 413 and a message naming
  the limit**, instead of a 400 that said "length limit exceeded".
- **Streamed replies no longer arrive in bursts on a client elsewhere on the
  network.**
- **A rate-limited client is told how long to wait.** The provider's
  `retry-after` header is passed on.

[Fono 0.22.0 on GitHub](https://github.com/bogdanr/fono/releases/tag/v0.22.0)

## 0.21.0

Runs Fono 0.21.0.

### Added

- **Fono connects itself to your coding agents.** When the daemon starts it
  adds its voice tools to every coding agent it finds (Claude Code, Codex,
  OpenCode, Goose, Forge, Crush, Cursor, Gemini CLI) and shows one
  notification naming them. No command to run and no file to paste into each
  project. Each agent is connected once: remove Fono from an agent and it
  stays removed. Claude Code is also set to stop asking before each Fono tool
  call.
- **Choose how much each agent talks, from the tray.** The new **Coding
  agents** submenu sets each agent to Conversation (speaks and listens), Speak
  only (speaks, questions stay on screen) or Muted. A change reaches sessions
  that are already running on the agent's next turn; you do not restart the
  agent to mute it or to bring the voice back. New agents start on Speak only,
  so an agent no longer opens the microphone unless you ask for that.
- **`fono agent-setup` now supports OpenCode, Goose and Crush.**
- **Herdr shows which agent is speaking or listening.** Inside Herdr, the
  agent using the voice gets a 🔊 or 🎤 before its name in the sidebar for as
  long as it lasts.
- **Coding agents wait their turn.** An agent that asked a question keeps the
  floor until your answer is captured, so another agent no longer starts
  talking while the microphone is open. After one agent speaks, a different
  agent waits until 60 seconds have passed in silence, which can look like a
  stalled agent. Agents can mark a progress update as `importance: "status"`;
  those are skipped, not queued, while another agent is talking.

### Changed

- **Setup uses all your saved API keys, not only the first.** `fono setup`
  used to find one working key, usually Groq, and configure everything from
  it. It now tests every saved key and proposes one setup: speech-to-text,
  cleanup and the voice each from the best key for the job. With Groq and
  Gemini keys, dictation runs on Groq and replies are spoken by Gemini, which
  speaks 130+ languages where Groq's voice speaks English only.
- **Adding a key no longer replaces a better voice.** Connecting a provider
  moves the voice to it only when its voice ranks higher than the one in use.
  The order is Gemini, Cartesia, ElevenLabs, OpenAI, OpenRouter, Deepgram,
  Groq, Speechmatics.
- **The Gemini voice uses Google's current model.** The default moves from
  `gemini-3.1-flash-tts-preview` to `gemini-3.8-flash-tts`, which replaces it.
  If your config names a TTS model, it is left alone.
- **Switching MCP off silences agents at once.** `fono use mcp-server off` (or
  the tray checkbox) used to apply only to agent sessions started afterwards.
  It now stops speech, listening and screen capture in sessions that are
  already running, and switching it back on resumes them.
- **Building from source needs Rust 1.88 or newer.** The stated minimum was
  1.82, but Fono already failed to build below 1.88. Release binaries are now
  built with Rust 1.100.

### Fixed

- **"Start Fono on login" now starts Fono on login.** The tray checkbox only
  saved a setting; nothing registered Fono with the session. It now writes an
  XDG autostart entry on Linux, the Run registry value on Windows and the
  LaunchAgent on macOS, and removes them when unticked. If you had ticked it
  before, Fono registers itself the next time it starts. A window manager
  with no autostart runner (plain i3, for example) ignores autostart entries:
  start Fono from its own config there.
- **Codex setup now works.** `fono agent-setup codex` wrote a file Codex never
  reads and reported success. It now adds Fono to Codex's `config.toml`,
  honours `CODEX_HOME`, and keeps your comments and other settings.
- **A cloud outage no longer loses a dictation or silences a reply.** When a
  cloud speech-to-text or text-to-speech request fails (rate limit, server
  error, network, timeout, rejected key), Fono redoes it with a local model
  that is already downloaded and shows one notification. After a rate limit
  or a network failure it stays local for 60 seconds. Nothing is downloaded
  for this: with no local model on disk, the error is reported as before.
  Live (streaming) dictation, cleanup and the assistant are not covered yet.
- **Two security advisories in bundled libraries are closed.** SQLite could
  return uninitialised memory when opening a database next to a crafted
  `-wal` file (RUSTSEC-2026-0459), and the `url` library could overflow the
  stack on nested `blob:` URLs (RUSTSEC-2026-0592). Both libraries are
  updated.

[Fono 0.21.0 on GitHub](https://github.com/bogdanr/fono/releases/tag/v0.21.0)

## 0.20.1

Runs Fono 0.20.1.

### Fixed

- **A fresh install answers within a second.** Fono used to download its
  models (about 400 MB) before it started listening, so Home Assistant
  couldn't reach a new install for 20 seconds or more. It now starts right
  away and downloads in the background. Until a model arrives, requests that
  need it fail with "still downloading, try again in a minute".
- **On a CPU without AVX2 and no cloud key, Fono runs instead of giving up.**
  It used to skip its Wyoming server, so Home Assistant never found it. Now
  text-to-speech, the wake word and the assistant work, and speech-to-text
  says it needs a cloud API key.
- Fono no longer downloads local models a CPU can't run.

[Fono 0.20.1 on GitHub](https://github.com/bogdanr/fono/releases/tag/v0.20.1)

## 0.20.0

- Two options: a cloud API key and the languages. Fono recognises the provider and uses
  it for speech, voice and the conversation agent. Everything else moved to
  the Fono panel in the sidebar.
- Home Assistant discovers Fono, and Fono offers itself as a conversation
  agent.
- Home control: on first start the app sets up Home Assistant's Model
  Context Protocol Server integration and connects the assistant to it.
  (#1)
- Port 11434 serves Fono's OpenAI- and Ollama-compatible API. Other devices
  need a key created in the panel. (#2)
- Fono takes its languages from Home Assistant on first start: the
  preferred voice assistant's, Home Assistant's own, the other voice
  assistants', then English. A **Languages** option sets them by hand. (#3)

## 0.14.0

- Track Fono 0.14.0 and pin the base image to the release tag
  (`ghcr.io/bogdanr/fono:v0.14.0`) instead of `:latest`.
- Add the add-on icon and logo.

## 0.11.0

- Initial release. Home Assistant add-on wrapping the Fono Wyoming server
  image (`ghcr.io/bogdanr/fono`): local speech-to-text and text-to-speech on
  port 10300, with options for languages, models, local/cloud backends, and
  voices. GPU acceleration is CPU-fallback only in this release.
