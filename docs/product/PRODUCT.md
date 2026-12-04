# Forge Lab: Product scope

> **Forge Lab: where knowledge meets intelligence.** A private, model-neutral AI workspace: chat with any model, keep your conversations, and get answers grounded in your own documents, on your own machine first.

## Vision and mission

**Vision:** a single workspace where people talk to AI, keep that work, and turn their own documents into reliable, cited answers, without giving up control of where their information goes.

**Mission:** make trustworthy, context-aware AI accessible while keeping the user in control of models, data and privacy.

## Product principles

1. **Private by default.** Local models first; content leaves the device only when the user chooses a provider that requires it, and the product always shows where processing happens.
2. **Any model, one experience.** Switching models or providers never changes how the product works.
3. **Grounded or honest.** Knowledge answers show their sources; when the sources do not support an answer, the product says so.
4. **Nothing hidden.** Processing states, failures and limits are visible and explained, with a recovery action.
5. **Scope discipline.** A narrow product that works beats a broad one that half works.

## Who it is for

These are target personas, not existing users: software professionals working with documentation; researchers and analysts working through reference material; product managers exploring requirements; learners studying complex subjects; and people who want to use local models privately.

## Product areas

| Area | Purpose |
|---|---|
| **Chat** | Streamed conversations with a chosen model; stop, regenerate, edit |
| **Conversations** | Saved, searchable, renamable, exportable history |
| **Documents** | Upload, processing status, library management |
| **Knowledge** | Choose which documents a conversation can use; cited answers; passage viewer |
| **Models & Settings** | Providers, model readiness, locality, defaults, theme, data controls |
| **Dashboard** (later) | Recent activity, processing in progress, readiness at a glance |

## Release scope

**First release (committed):** open Forge Lab, choose a locally installed model, send a message, watch the answer stream, stop it, and get clear errors when the model runtime is unavailable. Nothing is saved yet.

Following releases, in order: persistent conversations → document upload → knowledge-grounded answers → reliable background processing → external providers → retrieval quality and safety → packaged local delivery → desktop app → connected tools (read-only first).

## Feature catalogue

Status: **Built**, **Planned** (release given), or **Not planned** (with the reason; changing it needs a decision record).

### Chat

| Feature | Release | Status |
|---|---|---|
| App shell, sidebar, navbar, light and dark theme | Foundation | Built |
| Send a message, streamed answer | 1 | Planned |
| Stop generation | 1 | Planned |
| Model picker with readiness | 1 | Planned |
| Suggested prompts on the empty state | 1 | Planned |
| Markdown, code blocks with copy, tables | 1 | Planned |
| Copy an answer | 1 | Planned |
| Actionable error states with retry | 1 | Planned |
| Keyboard shortcuts (send, newline, stop, new chat) | 1–2 | Planned |
| Regenerate an answer (alternatives kept) | 2 | Planned |
| Edit a sent message and resend (branches kept) | 2 | Planned |
| Per-conversation instructions (system prompt) | 2 | Planned |
| Global custom instructions | 2 | Planned |
| Switch model mid-conversation, with the model shown on each answer | 2 | Planned |
| Attach a file to a message | 4 | Planned |
| Image input for vision-capable models | Later | Not planned yet: needs a provider-contract extension |
| Compare answers from two models side by side | Later | Not planned yet |
| Voice input and output | | Not planned: a large surface for little V1 value |
| Web search | | Not planned: sends queries off the device; would need an opt-in decision |
| Artifacts or canvas (live documents and apps) | | Not planned: a separate product surface |

### Conversations

| Feature | Release | Status |
|---|---|---|
| Saved history that survives restarts | 2 | Planned |
| Rename, delete, resume | 2 | Planned |
| Search across conversations | 2 | Planned |
| Automatic titles (from the same model the user chose) | 2 | Planned |
| Export as Markdown or JSON | 2 | Planned |
| Pin, archive | Later | Planned |
| Folders or projects (conversations plus knowledge plus instructions) | 7 | Planned |
| Cross-conversation memory | | Not planned: privacy-sensitive; would need explicit, inspectable controls |
| Shareable links | | Not planned: requires hosting |

### Documents and knowledge

| Feature | Release | Status |
|---|---|---|
| Upload PDF, DOCX, Markdown, text (drag and drop) | 3 | Planned |
| Document library with status, size, pages, date | 3 | Planned |
| Visible processing states and failure reasons, with retry | 3 | Planned |
| Duplicate detection | 3 | Planned |
| Ask questions about documents, with citations to page or section | 4 | Planned |
| "The documents don't support an answer" | 4 | Planned |
| Choose the knowledge sources for a conversation | 4 | Planned |
| Passage viewer behind each citation | 4 | Planned |
| "Grounded" versus "general" answer label | 4 | Planned |
| Processing continues after the window closes | 5 | Planned |
| Multi-document questions; better retrieval | 7 | Planned |
| Collections, tags, filters | 7 | Planned |
| Scanned PDFs (OCR) | Later | Not planned yet |

### Models, privacy and settings

| Feature | Release | Status |
|---|---|---|
| Local models through Ollama | 1 | Planned |
| Guided setup when no model is installed | 1–2 | Planned |
| External providers (OpenAI-compatible) with "test connection" | 6 | Planned |
| Locality badge on every model and answer (on device, local network, external) | 6 | Planned |
| Confirmation before the first send to an external provider | 6 | Planned |
| Credentials stored securely; rotate and delete | 6 | Planned |
| Default model; model descriptions and capabilities | 6 | Planned |
| Delete all local data | 2+ | Planned |
| Desktop app with an optional bundled local model | 9 | Planned |
| Telemetry or analytics | | Not planned: conflicts with the privacy promise |

### Connected intelligence

| Feature | Release | Status |
|---|---|---|
| Read-only connectors (local folders, Git repositories) | 11 | Planned |
| Tool actions that change things, each approved by the user | 11 | Planned |
| Action history | 11 | Planned |
| Autonomous agents | | Not planned |

## Success measures

There is no baseline yet. Each measure needs one before any claim is made.

| Measure | Why it matters | How it is observed (locally, without telemetry) |
|---|---|---|
| Time to first token; total response time | Perceived quality of chat | Per-response timings shown in a diagnostics view |
| Response completion rate (completed, cancelled, failed) | Reliability | Message status counts |
| Document processing success rate, and failures by reason | Trust in the knowledge features | Document status and failure codes |
| Retrieval hit rate, citation correctness, refusal accuracy | Grounding quality | The labelled evaluation set, run on every retrieval or prompt change |
| Share of answers grounded in documents versus general | Knowledge adoption | Answer labels |
| Setup completion (first successful answer after install) | Onboarding friction | Manual usability testing |

## Positioning against other chat apps

Individual capabilities here exist in other products. The intended difference is the **combination**: local-first operation, any model through one experience, document-grounded answers with verifiable sources, and an explicit, visible privacy guarantee, in one workspace. No claims of superior accuracy, cost or uniqueness are made without evidence.
