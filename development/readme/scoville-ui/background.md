## Background

Interface work, including WordPress admin pages, shaped Scoville UI. Repeated problems
with spacing, alignment and interaction showed why plausible code and a good
screenshot are not enough. Usability still needs the people who will use the
product.

In reviews of 22 interface defects from my own projects, Claude Opus 5.5 found
12 with Scoville UI and 10 without, and `gpt-6.2-sol` found 9 with Scoville UI
and 6 to 7 without.

The [full instructions]({{ var: contract_url }}) are what the agent reads. The
working rules are in the Skill itself, so routine UI changes don't need web
research. The [development notes]({{ include: suite.repository }}/blob/main/members/scoville-ui/development/README.md)
list the design systems and guidelines these rules come from.
