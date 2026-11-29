# Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead)
# https://www.youtube.com/watch?v=IMSYKloMFrE
# ingested 2026-11-29 via summarize + opencode

Anthropic's engineers stopped building a new agent for every task after finding the general agent underneath is more universal than expected; what was missing was domain expertise, which is exactly what skills supply. The speaker, Jay (as heard), a data-science-trained creator who leads an AI business inside a large AI community, walks through six levels of using agent skills, arguing that fewer agents loaded with excellent skills beat a fleet of hundreds of half-trained ones. Skills launched in October a little over a year before the video, have become an open standard adopted by more than 70 platforms, and have evolved from written SOPs into a much broader tool.

## Fewer Agents, Better Skills

Jay compares the stack to a computer: the chip is the AI model, the operating system harnessing it is the agent, and the apps installed on top are skills. You do not buy a new computer for each new capability; you install an app. Managing many agents is like managing 100 employees instead of a small core team of A-plus people. Anthropic engineer Barry Jean (as heard) says the team once believed in many agents too, until they saw that one general agent, such as Claude Code, can already do work across several fields.

## Anatomy of a Skill

In Barry's words, skills are essentially just folders. The key file is skill.md, a markdown file whose header carries the skill's name and description. That description matters most: it is what Claude matches your request against to decide whether to open the toolbox at all. The rest of the folder holds the steps for the job in plain English, plus optional examples, templates, or custom software specific to that skill.

Anthropic visualizes three layers. At the core is the model. The second layer, the agent harness, is a set of plain-English system prompts Anthropic pre-injects whenever you use Claude Code, plus your own context such as Claude.md files and the agent's memory. The third layer is the skills the agent plugs into. Practically, "don't make many agents" means you do not need many workspace folders in Claude Code's sidebar, each with separate Claude.mds and memory files. Jay keeps one workspace folder called Robo, which now holds about 600,000 files, and "skill maxes" that single agent instead of retraining fresh workspaces.

## What Changed Since Launch

Skills became an open standard, with Anthropic leading. Over 70 platforms, including ChatGPT, Cursor, and GitHub Copilot, adopted the same format, so a skill built for Claude can work in other tools and pays dividends even if you switch providers. Skills also outgrew their origin as SOPs, lists of steps for an agent to follow.

## The Levels

Level zero, writing a skill yourself, is the one Jay never recommends; skip straight to level one, having Claude write skills with Anthropic's best practices via Skill Creator, the free skill bundled with Claude Code and listed out of the box in the Claude app. Tell Claude to use it by default for every new skill. A consultancy could ask for a skill that turns call notes or transcripts into a one-page proposal, including your best past proposals so it learns your layout and tone.

Level two is how he recommends most people create skills: do the job once, then skillify it. Tell Claude you will do the task together once, that it should watch every correction you make, and that at the end you want the session turned into a skill using Skill Creator. Correct Claude like an intern, then ask it to pull the steps and corrections straight from the chat. Each repeat run with new edge cases refines the skill further. Jay's own animate skill, used for his video animations, is continuously refined this way for consistent results across videos.

Level three covers visual tasks where showing beats telling. In the Claude desktop app, click the plus button, choose record a skill, record the task, and talk it through as you would train a new hire. Claude reviews the recording plus audio and proposes a skill. For a supplier website that is not MCP enabled, you can record one login walkthrough so Claude learns to click the buttons itself and drive your browser.

Level four is recognizing that skills need not be steps at all. A database skill is a shortcut holding links to your data, for example per-customer purchase history, communications, and customer lifetime value, letting an e-commerce brand invoke personalized context inside automations. Artifact skills create artifacts, bundling brand colors, fonts, and layouts; Jay's generates all his on-brand PDF guides. Definition skills pin down a single word, like his slash wildcard skill defining what he means by wildcard ideas, or GrillMe by BadPoka, a few lines telling Claude to interview you about your plan one question at a time. A skill can be as big as a library or as small as one sentence.

Level five uses skills others built. Anthropic's marketplace sits alongside your skills in the Claude app, with a browsable directory of partner skills from Notion, Figma, and Atlassian. Because skills are an open standard, skills made for Codex or Cursor usually work in Claude too; skills.sh from the Vercel team ranks skills by installs. Rather than browsing yourself, hand the directory to Claude and have it recommend skills for your setup. Only use skills from sources you trust, have your agent check anything before installing, and tweak or personalize online skills for your own setup.

## Level Six: No Skills at All

Occasionally run Claude with no skills. Boris Journey (as heard), creator and technical lead for Claude Code, said in an interview that every six months you should delete your Claude.mds, skills, and hooks and see what the model does. With smarter models such as Fable and Opus 5.5 (as heard), the detailed instructions skills accumulate over time sometimes hamstring their output. You do not need to delete files; run a task once with the skill and once without, and compare. Jay's wildcard definition skill exists precisely to let the model surprise him with animation styles beyond the agreed ones, which often produces styles he would never have instructed. The pattern mirrors the bell-curve meme: start simple, pile on knowledge in the middle, then realize the complexity was unnecessary. An SOP built on old beliefs about what models could do can hold a newer model back. Boris calls this hobbling, when the model could do something and you are just getting in its way. The idea was so prevalent on the Claude Code team that they cut Claude Code's system prompt by 80 percent, since instructions written for older models did not apply to current models' intelligence.

## People and Artifacts Referenced

- Barry Jean (as heard), Anthropic engineer: internal findings on the universality of the general agent and the definition of skills as folders (no specific artifacts named)
- Boris Journey (as heard), creator and technical lead for Claude Code: interview recommending periodic deletion of Claude.mds, skills, and hooks; the concept of "hobbling"; the 80 percent system prompt cut
- BadPoka (as heard): GrillMe skill, a one-question-at-a-time plan interviewer
- Jay (as heard), the speaker: Robo workspace folder, second brain system, animate skill, slash wildcard definition skill, PDF guide artifact skill
- Anthropic: Claude, Claude Code, Skill Creator, skill format open standard, agent harness visualization, skills marketplace with partner directory
- Notion, Figma, Atlassian: partner skills in Anthropic's marketplace
- Vercel: skills.sh, a skill directory ranked by installs
- ChatGPT (OpenAI), Cursor, GitHub Copilot, Codex: platforms adopting the skill format or cited for cross-compatibility
