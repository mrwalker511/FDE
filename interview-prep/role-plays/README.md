# Customer role-plays

*Part of the [interview prep kit](../README.md)* · [Scenario briefs](scenarios.md) · [Role-player cards](role-player-cards.md)

Six customer conversations an FDE has to handle well, each 15 to 20 minutes, with a rubric. Five continue the fictional [Kestrel Valley Health](../../discovery/mock-customer/README.md) engagement after the scope is signed; one is a different customer, so you practice a technical executive too.

These cover the reported "customer scenario" and behavioral prompts in FDE loops: explaining a complex idea to a non-technical customer, disagreeing with a customer, pushing back on a senior stakeholder, and staying calm when something breaks (see the [loop overview](../loop-overview.md)). They also work for real life: every one of them will happen on your work deployment.

## The scenarios

| # | Scenario | Who you're talking to | The skill |
|---|---|---|---|
| 1 | [Expand before we've proven it](scenarios.md#1-expand-before-weve-proven-it) | Dana, VP of Revenue Cycle | Saying no to scope creep, protecting the readout |
| 2 | [The bad week](scenarios.md#2-the-bad-week) | Rosa, then Dana | Owning an incident, clear status under pressure |
| 3 | [The architecture review](scenarios.md#3-the-architecture-review) | Priya, Director of Information Security | Precise technical answers, not knowing something well |
| 4 | [The skeptical nurse](scenarios.md#4-the-skeptical-nurse) | Marcus Bell, RN | Earning trust, explaining evals to a clinician |
| 5 | [The CFO readout](scenarios.md#5-the-cfo-readout) | Grace Muñoz, CFO | Business results in plain terms, honest about what's unproven |
| 6 | [Why not just fine-tune?](scenarios.md#6-why-not-just-fine-tune) | Sam Ortiz, CTO at Larkspur Outfitters | Disagreeing with a technical exec who's half right |

Read only the [scenario briefs](scenarios.md) if you're practicing. The [role-player cards](role-player-cards.md) hold what the other person knows and won't say unless asked, so reading them first spoils the practice.

## How to run one

1. Read your brief and take five minutes to plan: your goal, the one thing you must say, the one question you most need answered.
2. Run the conversation for 15 to 20 minutes, out loud, with a friend reading the role-player card or with Claude using the prompt below. Record it if you can.
3. Score yourself on the rubric, then compare with "What good looks like" at the end of the role-player card.
4. Write one line in your [story bank](../behavioral/story-bank.md) if it taught you something you'd say in an interview.

### With a friend

Give them [role-player-cards.md](role-player-cards.md) and tell them which card to read. Ask them to follow its rules on when to reveal facts and to push back as the card says. Ask them to score you on the rubric before you discuss it.

### With Claude

Paste this into a new chat with [role-player-cards.md](role-player-cards.md) attached. Change the scenario number each time.

```markdown
# Role-play: FDE customer conversation

You are playing the customer in scenario **1** from the attached role-player cards. The organizations and people are fictional. I am the forward deployed engineer.

## How to play

- Stay in character for the whole conversation. Speak as the person on the card would, in short, natural replies.
- Open with the card's "Opening line".
- Use only the facts on the card. If I ask something the card doesn't cover, give a short, plausible answer that doesn't change the situation.
- Reveal each item under "Only if asked well" only when my question matches its trigger.
- Push back the way the card's "How you push" section says. Don't make it easy, and don't be cruel.
- Don't coach me during the conversation.
- If I reach the card's "What would make you agree", agree, and close the conversation naturally.

## When I type "END ROLE-PLAY"

Step out of character and give me feedback:

1. A score from 1 to 4 for each rubric row below, with one sentence of evidence each.
2. The two moments where I did best, quoted.
3. The two moments that hurt me most, quoted, with what I could have said instead.
4. Which hidden facts I uncovered and which I missed.
5. A rough share of the time I spent talking versus listening.

## Rubric rows

Listening, clarity for this audience, honesty about limits, holding the boundary, a next step agreed, staying calm.
```

## Rubric

Score each row from 1 to 4. Aim for 3s across the board, with a 4 in at least two rows.

| Row | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Listening | Talks past them; pitches | Asks questions but doesn't use the answers | Asks for specifics and builds on what they say | Finds the concern under the stated one and names it back to them |
| Clarity for this audience | Jargon, or too much detail | Clear but not fitted to the person | Leads with what this person cares about, in their words | One sentence they could repeat to their boss |
| Honesty about limits | Overpromises or hides a problem | Admits limits only when cornered | States what's known, unknown and unproven without being asked | Turns a limit into a plan with a date |
| Holding the boundary | Agrees to everything | Says no but loses the relationship | Says no to the request and yes to the goal behind it | Offers a trade they choose between |
| Next step agreed | None | Vague ("let's follow up") | A specific next step | A next step with an owner and a date, confirmed back |
| Staying calm | Defensive or flustered | Steady but stiff | Steady and warm | Lowers the temperature in the room |

## Phrases that hold up

From the [discovery workflow's saying no well](../../discovery/workflow.md#saying-no-well), plus a few for the moments here:

- "That's a good second phase. Can we prove the first one before we add it?"
- "If we add that, the readout moves out by about three weeks. Which would you rather have?"
- "Here's what happened, what we've done, and what's still open."
- "I don't know yet. I'll have the answer by Thursday at noon."
- "What would you need to see to be comfortable with this?"
- "I'd rather show you the number than tell you it's good."
