# Skills

Skills for coding agents: Claude Code, Codex, Cursor, OpenCode, Gemini CLI, GitHub Copilot and others.

## Install

```sh
npx skills add PeterAkande/skills
```

It asks which skills you want and which agents to add them to. To skip the questions and install one skill for all your projects:

```sh
npx skills add PeterAkande/skills --skill launch-video --global --yes
```

Get the latest versions later:

```sh
npx skills update
```

## Skills

| Skill | What it does | Needs |
| --- | --- | --- |
| [launch-video](launch-video/SKILL.md) | Makes a short product launch video with your real product on screen, sound effects and a licensed song, and a phone version for Reels and TikTok | [uv](https://docs.astral.sh/uv/), [ffmpeg](https://ffmpeg.org) |

## Work on these skills

```sh
git clone https://github.com/PeterAkande/skills.git
cd skills
./link.sh
```

`link.sh` links the skills into your agents' folders instead of copying them, so your edits are live. Run it again after you add or rename a skill.
