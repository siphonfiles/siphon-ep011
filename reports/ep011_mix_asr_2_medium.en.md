# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | BAD 0.77 | two thousand and three → 2003; nineteen → 19 | 2003, Elizabeth Holmes is 19, a student at Stanford, and she starts a company. |
| a2 | OK 1.00 |  | Soon, she drops out to run it, she calls it Theranos. |
| a3 | OK 1.00 |  | The idea is simple and it is huge. No needles in the arm, no vials. |
| a4 | OK 1.00 |  | a few drops from a finger, into a small machine, and the results come back fast and cheap. |
| a4b | OK 1.00 |  | To see why that sounded like magic, think about a normal blood test. |
| a4c | CHECK 0.93 | millilitres → milliliters | A nurse finds a vein and fills a few tubes, several milliliters of blood. |
| a4d | OK 1.00 |  | A finger prick gives you a tiny fraction of that, fewer molecules to measure, and a weaker signal. |
| a4e | OK 1.00 |  | Doing hundreds of tests on that would have changed medicine if it worked. |
| a5 | BAD 0.59 | nine hundred and forty five → 945; dollars → ∅ | Investors pour in about $945 million. |
| a6 | OK 1.00 |  | Former cabinet secretaries join her board. Walgreens puts her tests in its stores. |
| a6b | OK 1.00 |  | The company keeps almost everything secret. Even many of its own staff don't see the whole picture. |
| a7 | BAD 0.90 | twenty fourteen → 2014 | By 2014, she is on magazine covers called The Youngest Self-Made Woman Billionaire. |
| a8 | OK 1.00 |  | There was just one problem. |
| a9 | OK 1.00 |  | The court record says the machine couldn't do what she said. |
| b1 | OK 1.00 |  | The machine had a name, the Edison. |
| b2 | BAD 0.86 | three hundred → 300 | Theranos worked on about 300 tests for small blood samples. |
| b3 | OK 1.00 |  | According to the appeals court, only 12 of them were ever run on the Edison. |
| b4 | OK 1.00 |  | The rest went to machines made by other companies, some of them quietly modified. |
| b5 | OK 1.00 |  | So what happened when important visitors came to see it working? |
| b6 | OK 1.00 |  | The court says the Edison would run something called a null protocol. |
| b7 | OK 1.00 |  | It looked busy, it tested nothing. |
| b8 | OK 1.00 |  | and the visitor's sample was taken away and run in secret on someone else's machine. |
| b9 | OK 1.00 |  | Then there were the reports. |
| b10 | BAD 0.80 | glaxo smith kline schering plough → glaxosmithkline sharingplow | Investors were shown studies with the logos of big drug companies on them. Pfizer, GlaxoSmithKline, SharingPlow, |
| b11 | OK 1.00 |  | Those companies said they had never validated the technology and never agreed to the logos. |
| b12 | OK 1.00 |  | Holmes admitted she added the logos herself. |
| b13 | OK 1.00 |  | Investors were also told the machines were used by the military in the field. |
| b14 | CHECK 0.94 | defence → defense | The former Defense Secretary, James Mattis, testified that the Edison was never used on a single service member. |
| b15 | CHECK 0.91 | twenty thirteen → 2013 | And on a call with investors in December 2013, Holmes described work with special operations forces. |
| b16 | OK 1.00 |  | Then Walgreens investors heard the partnership was expanding. |
| b17 | OK 1.00 |  | According to the court, it was actually shrinking. |
| c1 | OK 1.00 |  | Now follow the money. |
| c2 | BAD 0.73 | twenty twelve → 2012; twenty thirteen → 2013 | In 2012 and 2013, Theranos had no revenue at all. |
| c3 | BAD 0.59 | fifty seven → 57; dollars → ∅; ninety two → 92 | it lost $57 million, then $92 million. |
| c4 | BAD 0.83 | twenty thirteen → 2013; fifteen → 15; dollars → ∅ | By late 2013, it had $15 million left and was burning up to $2 million a week. |
| c5 | OK 1.00 |  | That is when the big new money came in. |
| c6 | BAD 0.69 | twenty fifteen → 2015; two hundred and thirty → 230; dollars → ∅ | One investor was shown a projected profit for 2015 of $230 million. |
| c7 | BAD 0.77 | two hundred → 200; dollars → ∅; defence → defense | Another was told of $200 million in revenue from the Defense Department. |
| c8 | BAD 0.87 | twenty fifteen → 2015 | What did Theranos actually report to the tax office for 2015? |
| c9 | BAD 0.86 | point → ∅; dollars → ∅ | income of about $1.9 million. |
| c10 | OK 1.00 |  | The appeals court called the promise nothing more than a mirage. |
| c11 | BAD 0.88 | two hundred and thirty → 230 | Put the two numbers side by side. A promised profit of 230 million. A real income of under 2 million. |
| c12 | OK 1.00 |  | That gap is what the case was about. Not a bad bet on a new technology, what investors were told. |
| c13 | OK 1.00 |  | So far, a machine that ran 12 tests, demos that tested nothing, and money running out. |
| c14 | OK 1.00 |  | The next question is the one every fraud case turns on. Who knew? And what were they told? |
| d1 | BAD 0.88 | twenty fifteen → 2015 | In 2015, a reporter at The Wall Street Journal starts asking questions. |
| d2 | CHECK 0.91 | shultz → schultz | One of the sources is a young Theranos employee, Tyler Schultz. |
| d2b | OK 1.00 |  | His grandfather, the former Secretary of State George Shultz, sat on her board. |
| d2c | CHECK 0.92 | holmes → homes | Tyler told his grandfather the tests didn't work. His grandfather stood by homes. |
| d3 | OK 1.00 |  | Within three years, the company is gone. |
| d4 | BAD 0.77 | twenty eighteen → 2018; s e c → sec | In March 2018, the SEC charges Holmes with what it calls a massive fraud. |
| d4b | BAD 0.83 | seven hundred → 700; dollars → ∅ | It says more than $700 million were raised on exaggerated claims. |
| d4c | BAD 0.85 | five hundred thousand dollar → 500 000 | She settles without admitting or denying it. A $500,000 penalty, and she gives up control of the company. |
| d5 | OK 1.00 |  | Three months later, federal prosecutors indict her and her former business partner, Sunny Balwani. |
| d6 | BAD 0.86 | twenty twenty two → 2022 | January 2022. The jury finds Holmes guilty on four counts of defrauding investors. |
| d7 | BAD 0.88 | patients → patience | On the charges about patience, she is acquitted. |
| d8 | BAD 0.77 | four hundred and fifty two → 452; dollars → ∅ | The sentence, 11 years and three months and $452 million to pay back. |
| d8b | CHECK 0.90 | fifty four → 54 | Most of that goes to 12 investors. About 54 million goes to Walgreens and Safeway. |
| d9 | BAD 0.80 | thirteen → 13 | Balwani gets almost 13 years. |
| d10 | BAD 0.89 | twenty twenty five → 2025 | Her appeal fails. In 2025, the appeals court calls the company's claims half-truths and outright lies. |
| d10b | OK 1.00 |  | Balwani has now asked the Supreme Court to take his case. Holmes is not part of that petition. |
| e1 | OK 1.00 |  | So why is everyone talking about her again? |
| e2 | OK 1.00 |  | This autumn, a documentary came out in cinemas, you can see everything. |
| e3 | OK 1.00 |  | It was filmed at her home in the weeks before she went to prison. |
| e3b | BAD 0.89 | thirty four → 34 | 34 days of cameras inside the house. Her husband. Their two young children. |
| e3c | OK 1.00 |  | It premiered in September at the Telluride Festival and reached cinemas in October. |
| e4 | OK 1.00 |  | In it she says she never lied, that she always said what she believed. |
| e5 | OK 1.00 |  | The film shows a mother, a family, and a woman who still believes in the idea. |
| e6 | OK 1.00 |  | What it doesn't put in front of you is the evidence, the 12 tests, the null protocol, the logos. |
| e7 | CHECK 0.93 | shultz → schultz | Tyler Schultz, the whistleblower, has said she is still lying. That is his view. |
| e7b | OK 1.00 |  | Several critics make a narrower point. The film is a portrait. It is not a retrial. |
| e8 | OK 1.00 |  | The verdict isn't a view. It was upheld on appeal. |
| e9 | CHECK 0.91 | start up → startup | And there is one more scene. Her husband, Billy Evans, has his own blood-testing startup. |
| e10 | BAD 0.84 | point oh → zero | In the film he calls it Theranos 2.0. |
| e11 | OK 1.00 |  | His company says Holmes has nothing to do with it. |
| f1 | OK 1.00 |  | Here is where it stands. |
| f2 | OK 1.00 |  | In March this year, the judge cut her sentence by a year, under a rule for first-time offenders. |
| f3 | OK 1.00 |  | He wrote that this does not diminish the enormity of her crimes. |
| f4 | OK 1.00 |  | Prosecutors had objected. They said she had never accepted responsibility for the fraud. |
| f5 | BAD 0.82 | twenty thirty → 2030 | Her projected release date is now February, 2030. |
| f6 | BAD 0.88 | twenty twenty seven → 2027 | She is due to move to a halfway house in Austin, Texas, in August 2027. |
| f7 | OK 1.00 |  | She has also asked the president to commute her sentence. |
| f8 | OK 1.00 |  | As of the date this video was made, that request is still pending. |
| f9 | OK 1.00 |  | Her post online was short. This is not over. |
| f10 | BAD 0.72 | four hundred and fifty two → 452; dollars → ∅ | Meanwhile, the money. A judge ordered $452 million in restitution. |
| f11 | OK 1.00 |  | Prosecutors told the court she had paid back very little of it. |
| i1 | OK 1.00 |  | I'm Thomas Archer. This is the court record, not the movie. |
| i2 | OK 1.00 |  | Elizabeth Holmes was convicted, and her appeal failed. |
| i3 | BAD 0.67 | the thirteenth → 13th; twenty twenty six → 2026 | Everything here is as of 13th of December, 2026. |
| k1 | OK 1.00 |  | A drop of blood is a small thing, but it carries a lot of trust. |
| k2 | OK 1.00 |  | Patients trusted the result. Investors trusted the numbers. A jury looked at both. |
| k3 | OK 1.00 |  | You can watch the film. You can also read the record. |
| k4 | OK 1.00 |  | None of this is medical or financial advice. Sources are in the description. |
| k5 | BAD 0.86 | siphon → syphon | I'm Thomas Archer, this is Syphon Files. |
| m1 | OK 1.00 |  | in the next few minutes, the machine, the demos, the money, and what she says now. |
| t1 | OK 1.00 |  | One drop of blood, from the tip of your finger. |
| t2 | OK 1.00 |  | That was the promise, hundreds of tests, from a single drop. |
| t3 | CHECK 0.95 | dollars → ∅ | It built a company valued at about $9 billion. |
| t4 | OK 1.00 |  | In a new documentary, its founder says she never lied. |
| t5 | OK 1.00 |  | a jury heard something else. |
| t6 | CHECK 0.90 | three hundred → 300 | Of about 300 tests, the trial evidence showed just 12 ever ran on her machine. |
| t7 | OK 1.00 |  | This is what the documentary doesn't show you. |

39 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a4e | Doing@0.0s p0.59, if@2.5s p0.46 |
| a7 | The@3.3s p0.29 |
| b4 | The@0.0s p0.53 |
| b6 | null@2.6s p0.59 |
| b14 | Defense@0.5s p0.50 |
| b15 | And@0.0s p0.53, special@4.5s p0.48 |
| b16 | investors@0.9s p0.51 |
| c3 | it@0.0s p0.60 |
| c7 | Defense@2.9s p0.55 |
| c9 | income@0.0s p0.56 |
| c10 | nothing@1.7s p0.11 |
| d1 | The@1.8s p0.60 |
| d2 | Schultz.@3.2s p0.56 |
| d2c | homes.@4.3s p0.25 |
| d4 | massive@4.4s p0.15 |
| d4b | exaggerated@2.9s p0.55 |
| d4c | She@0.0s p0.48 |
| d7 | patience,@1.0s p0.45 |
| d8 | The@0.0s p0.47, 11@0.8s p0.43, three@1.7s p0.55, and@2.3s p0.53 |
| d10 | half@5.1s p0.28 |
| e1 | So@0.0s p0.45 |
| e3c | at@1.4s p0.54 |
| e6 | null@3.9s p0.56 |
| e7 | Schultz,@0.5s p0.55 |
| e9 | startup.@4.6s p0.56 |
| i3 | of@2.2s p0.39 |
| k2 | Patients@0.0s p0.44 |
| k3 | You@0.0s p0.56 |
| m1 | in@0.0s p0.55 |
| t1 | One@0.0s p0.54 |
