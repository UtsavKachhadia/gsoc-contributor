# Designing GSoC Intelligence

The plugin contains a coordinator plus eight independently invocable skills. Each entry point names a concrete decision or deliverable. Supporting commands and uncommon cases live in linked references. Public GitHub and GSoC facts flow through read-only collectors or the host's connected tools. The workflow verifies volatile evidence before changing a patch, publishing a PR, or sending a message.

| Source reviewed | Pattern used here |
| --- | --- |
| [Matt Pocock's skill-writing and handoff examples](https://github.com/mattpocock/skills/tree/de544d8/skills/productivity) | Put the triggering branch next to the reference and save a compact, dated handoff that links to existing evidence. |
| [Superpowers' skill-writing and verification examples](https://github.com/obra/superpowers/tree/22f0b46/skills) | Test realistic failure scenarios and attach actual command results to completion claims. |
| [Karpathy guidelines](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c60614/skills/karpathy-guidelines) | Set a falsifiable result before editing and keep changed behavior tied to the issue. |
| [Awesome LLM Apps' agent skills](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/152095a/agent_skills) | Keep deterministic collection in scripts, use evidence from Git history when needed, and review every suspicious change against the intended scope. |
| [Addy Osmani's engineering skills](https://github.com/addyosmani/agent-skills/tree/57d90c8/skills) | Route by lifecycle stage, derive conclusions from primary sources, and verify the test evidence during review. |
| [Public system-prompt archive's research example](https://github.com/asgeirtj/system_prompts_leaks/tree/2a8e839/Anthropic/claude-code/skills/deep-research) | Separate source collection, claim verification, and synthesis. Our authorities remain public project evidence and published tool documentation. |

The [Agent Skills specification](https://agentskills.io/specification) defines the skill directory layout. The [creation guide](https://agentskills.io/skill-creation/best-practices) covers linking resources and choosing scripts. OpenAI's [skill guide](https://developers.openai.com/plugins/build/skills) and [packaging guide](https://developers.openai.com/plugins/build/plugins) cover discovery, metadata, and the portable manifest.

## Evaluate a change

Run the collector tests for deterministic behavior. For model behavior, run the prompts in [scenarios.json](../evals/scenarios.json) in fresh conversations and inspect selected skills, tool calls, generated files, and final responses. Compare the same case and fixtures across revisions with the same model. Mark scenarios blocked by missing tools or state as unevaluated. Package installation, helper tests, and model behavior are separate results. See the [OpenAI eval guide](https://developers.openai.com/blog/eval-skills) and [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills).
