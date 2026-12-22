# Overlord Codex Community Edition

Give Codex a project lead, specialist roles and a local dashboard. Describe the result you want in plain language. Start with a read-only assessment, choose what to approve, and bring in specialists only when they add value.

**19 skills · 72 agent profiles · macOS and Windows · MIT**

## Paste this into Codex

Use a local Codex chat with filesystem and terminal access. A normal web conversation cannot install files on your computer.

```text
Install Overlord Codex Community Edition v1.0.0 for my local user from
https://github.com/dukesaru/overlord-codex-community
Use a fresh short path outside my projects. Download the v1.0.0 source ZIP or clone that tag. Read README.md and inspect install.py first. Use Python 3.11+ to run install.py preview, install.py install and install.py verify with -I -B. Stop on conflicts or missing prerequisites. Preserve existing files. Do not change any projects, connect accounts, start background services or upload data. Confirm 19 skills and 72 agent profiles, tell me where you saved the installer and show me how to start a read-only assessment in a fresh Codex chat.
```

## First project

Open a new Codex chat in your own project directory. Try these requests separately.

| Request | What to expect |
|---|---|
| `$org-overlord onboard this project` | A read-only assessment, portability gaps, and one proposed next step |
| `$org-overlord help me design three game prototypes` | A brief and a comparison plan using relevant specialists |
| `$overlord-hq` | An optional local view of agent activity and reported token usage |
| `$project-continuity check my progress` | A local checkpoint review. Sharing requires separate authorization |

Browse [the skills](skills), [agent profiles](agents), [department guides](skills/overlord-codex/references) and [feature map](FEATURE_MAP.md). Profiles are available roles. Actual delegation depends on host support and instructions. The coordinator can use the same expertise inline.

## Manual installation

[Download v1.0.0](https://github.com/dukesaru/overlord-codex-community/archive/refs/tags/v1.0.0.zip) and extract to a short path. Use a standard local Codex profile. The installer requires Python 3.11+ and its standard library. Keep the extracted folder to remove this version later.

From that folder on macOS:

```sh
python3 -I -B install.py preview
python3 -I -B install.py install
python3 -I -B install.py verify
```

On Windows in PowerShell:

```powershell
py -3 -I -B install.py preview
py -3 -I -B install.py install
py -3 -I -B install.py verify
```

The offline installer checks package hashes and names. It installs into `~/.agents/skills` and `~/.codex/agents`. Existing conflicting files stop the installation. Do not overwrite a personal edition. For side-by-side use choose a separate OS user. Restart Codex if a fresh chat cannot find the skills.

## Control and privacy

- Each OS user has a separate `~/.overlord-community` folder for the install receipt and local SQLite memory. Projects use scoped IDs. Anyone with access to the OS account may be able to read these files. Keep credentials out of notes.
- No automatic updater, publisher account connection, device reporting or background service is installed. Optional handoffs use your own Git repositories. Named private project discovery requires Git and a signed-in GitHub CLI. Review outbound changes first.
- HQ is opt-in. Its Python process reads the local Codex thread database and recent log records for this chat and descendants. Those records can contain private text. The viewer exposes selected labels, status and counters via a temporary loopback URL. Keep the URL private. It expires after 15 idle minutes. Internal Codex formats may change. Overlapping thread counters are not a bill.
- Optional media checks can require Pillow and imageio-ffmpeg. Browser tests require a browser tool. Reference guides are background material. Review project-specific commands before running them.

## Remove or update

Use the same interpreter and flags with `install.py remove` from this exact release. Removal stops on changed managed files and preserves memory. Review any local edits before replacing versions. Install a newer release manually after removal.

[Contribute](CONTRIBUTING.md) · [License](LICENSE) · [Third-party notices](NOTICE.md)

Independent community project. No affiliation with or endorsement by OpenAI.
