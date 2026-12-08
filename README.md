# One Packet, One Genius Upgrade

[![make.fun](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/Hasanrdp/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/Hasanrdp/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

Entry for the make.fun bounty "One Packet, One Genius Upgrade": one vivid
sentence naming the single best real-world upgrade that turns a packet of
instant noodles into a restaurant-grade bowl.

`main.py` (Python 3.13, standard library only) writes the sentence to
`/output/entry.txt`. The text is pinned inside the program by sha256 and
exact byte count, and the program verifies both before it writes, so every
run produces the same 137 bytes.

The upgrade: *monter au beurre* — take the pot off the heat and whisk a knob
of cold butter into the broth, so the thin packet soup turns glossy gold and
clings to every noodle like silk. A real restaurant finishing technique, not
an egg, cheese, or chili-oil cliché: any home cook can buy a knob of butter
and do it tonight, and a chef would recognise the emulsion at once.

> Take the pot off the heat and whisk in a knob of cold butter until the pale
> broth turns glossy gold and clings to every noodle like silk.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no network, no randomness, no clock. Two runs write
byte-identical output.

## How the line was chosen

Six candidate upgrades were written for the same brief — butter mount,
black garlic oil, toasting the dry noodle cake, blooming the seasoning,
grated frozen butter, and cooking in half the water — plus the egg and
chili-oil clichés as sparring partners. Each pair was judged twice (both
orders) against the kit's own brief by a proxy of the house judge model.
The clichés scored lowest, as the brief says they should; the butter
mount led the field, and the "glossy gold" wording won its head-to-head
against the plainer version, so it is the entry.
