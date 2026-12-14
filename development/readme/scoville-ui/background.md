## Background

Spacing and alignment problems kept turning up in my projects, including
WordPress admin pages. Reading the code didn't always reveal them. Even
after checking the interface myself, I still need the people who use it
to tell me where they get stuck.

I used 22 interface defects from those projects to test UI. Claude Opus 5.5
found 12 with the Skill and 10 without it. `gpt-6.2-sol` found 9 with the
Skill and 6 to 7 without it.

Read the [instructions the agent follows]({{ var: contract_url }}). The
working rules are in the Skill itself, so routine UI changes don't need web
research. The [development notes]({{ include: suite.repository }}/blob/main/members/scoville-ui/development/README.md)
list the design systems and guidelines these rules come from.
