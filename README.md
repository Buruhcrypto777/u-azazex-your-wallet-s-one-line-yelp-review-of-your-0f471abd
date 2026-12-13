# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Buruhcrypto777/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Buruhcrypto777/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

## The entry

> ★★☆☆☆ I know his PIN, his ex's birthday, and the $12.99/mo gym app untouched since March, yet I'm only consulted at 2 a.m. for $43 tacos. Great leather, terrible management. Still staying.

## Why this angle

Most wallet jokes start from emptiness: the wallet is broke, the wallet
got swiped, the wallet has seen better days. This one starts from
knowledge instead. A wallet is a strangely intimate object. It holds the
card whose PIN unlocks the account. It was there when an ex's birthday
still mattered enough to be remembered, typed, or celebrated. And it
watches $12.99 leave every month for a gym app nobody has opened since
March, a subscription that now functions less as exercise and more as a
monthly tribute to a version of its owner who had plans.

That setup earns the complaint that follows. For all the wallet knows,
it is never actually asked anything. It has no vote on the subscription,
no say in the budget, and no warning before the 2 a.m. taco order that
somehow reaches $43. It is only consulted at the register, at the exact
moment when consultation can no longer change the outcome. Anyone who
has ever been brought into a decision after the decision was made will
recognise the tone: tired, specific, and quietly keeping score.

The two-star rating is doing deliberate work. One star would be a breakup
letter. Five stars would be a lie the wallet is too worn to tell. Two
stars is the rating of a regular who keeps coming back to a place with
bad service because, for reasons it cannot fully defend, it is still its
place. "Great leather, terrible management" borrows the shape of a real
review, where the reviewer separates the physical premises from the
people running them, with the extra twist that here the reviewer is the
premises. The wallet is complimenting its own stitching while filing a
complaint about its owner.

The final two words keep the dig warm. "Still staying" tells you this is
not contempt; it is loyalty with a memory. The wallet could shame its
owner for the tacos and the untouched gym app, and it does, but it ends
by admitting it is not going anywhere. That fondness is what makes the
review feel lived-in rather than merely snarky. The wallet has carried
the cards, the coins, and the consequences for years, and after all of
it, it is still in his pocket, still ready for the next bad decision it
will not be consulted about.

## Craft notes

Every detail in the line is there to make the complaint belong to one
particular person rather than to spending in general. The PIN and the
ex's birthday establish what the wallet knows; the $12.99 monthly gym
app, untouched since March, establishes what it has watched being
wasted; the $43 of tacos at 2 a.m. establishes when it finally gets
summoned. Nothing in the line needs the word "empty" to land, because
the grievance was never really about the balance. It is about being the
closest witness to someone's financial life and still having no say in
it. At 188 characters, the review leaves a little air under the
199-character ceiling, which suits a voice that sounds too tired to use
every last character it was offered.

## How it runs

`main.py` is pure standard-library Python with no dependencies and no
randomness. Running it writes the one-line review, followed by a single
trailing newline, to `entry.txt` inside the directory named by the
`OUTPUT_DIR` environment variable, defaulting to `/output`. Before
writing, the script checks that the line is between 1 and 199 characters,
contains no newline of its own, and is not only whitespace, so an
accidental future edit fails loudly instead of producing an invalid
entry.
