"""Ep. 011 script (v3, 13 Dec 2026): "Elizabeth Holmes, Explained: What the Documentary Doesn't Show".
With Thomas (thomas=True lines, <= 11 words, one 5 s clip each). Sources: research/ep011-facts.md (F1-F27).
Information cut-off: 13 December 2026. The conviction is final ("convicted"). Moving facts carry "as of".
Rules: every line ends with a full stop, numbers in words, no scene longer than 5 s (long lines get two shots).
Writes sound/ep011/ep011_lines.json and three parts for parallel TTS."""
import json, os

T = True
L = [
# COLD OPEN
("t1", "One drop of blood. From the tip of your finger."),
("t2", "That was the promise. Hundreds of tests, from a single drop."),
("t3", "It built a company valued at about nine billion dollars."),
("t4", "In a new documentary, its founder says she never lied."),
("t5", "A jury heard something else."),
("t6", "Of about three hundred tests, the trial evidence showed just twelve ever ran on her machine."),
("t7", "This is what the documentary doesn't show you."),
# THOMAS INTRO + STATUS
("i1", "I'm Thomas Archer. This is the court record, not the movie.", T),
("i2", "Elizabeth Holmes was convicted, and her appeal failed.", T),
("i3", "Everything here is as of the thirteenth of December, twenty twenty-six."),
("m1", "In the next few minutes: the machine, the demos, the money, and what she says now."),
# ACT 1 — THE PROMISE
("a1", "Two thousand and three. Elizabeth Holmes is nineteen, a student at Stanford, and she starts a company."),
("a2", "Soon, she drops out to run it. She calls it Theranos."),
("a3", "The idea is simple, and it is huge. No needles in the arm. No vials."),
("a4", "A few drops from a finger, into a small machine, and the results come back fast and cheap."),
("a4b", "To see why that sounded like magic, think about a normal blood test."),
("a4c", "A nurse finds a vein, and fills a few tubes. Several millilitres of blood."),
("a4d", "A finger prick gives you a tiny fraction of that. Fewer molecules to measure, and a weaker signal."),
("a4e", "Doing hundreds of tests on that would have changed medicine. If it worked."),
("a5", "Investors pour in about nine hundred and forty-five million dollars."),
("a6", "Former cabinet secretaries join her board. Walgreens puts her tests in its stores."),
("a6b", "The company keeps almost everything secret. Even many of its own staff don't see the whole picture."),
("a7", "By twenty fourteen, she is on magazine covers, called the youngest self-made woman billionaire."),
("a8", "There was just one problem."),
("a9", "The court record says the machine couldn't do what she said.", T),
# ACT 2 — WHAT THE JURY HEARD
("b1", "The machine had a name. The Edison."),
("b2", "Theranos worked on about three hundred tests for small blood samples."),
("b3", "According to the appeals court, only twelve of them were ever run on the Edison."),
("b4", "The rest went to machines made by other companies. Some of them quietly modified."),
("b5", "So what happened when important visitors came to see it working?"),
("b6", "The court says the Edison would run something called a null protocol."),
("b7", "It looked busy. It tested nothing."),
("b8", "And the visitor's sample was taken away, and run in secret on someone else's machine."),
("b9", "Then there were the reports.", T),
("b10", "Investors were shown studies with the logos of big drug companies on them. Pfizer. Glaxo-Smith-Kline. Schering-Plough."),
("b11", "Those companies said they had never validated the technology. And never agreed to the logos."),
("b12", "Holmes admitted she added the logos herself."),
("b13", "Investors were also told the machines were used by the military, in the field."),
("b14", "The former defence secretary, James Mattis, testified that the Edison was never used on a single service member."),
("b15", "And on a call with investors in December twenty thirteen, Holmes described work with special operations forces."),
("b16", "Then Walgreens. Investors heard the partnership was expanding."),
("b17", "According to the court, it was actually shrinking."),
# ACT 3 — THE MONEY
("c1", "Now follow the money.", T),
("c2", "In twenty twelve and twenty thirteen, Theranos had no revenue at all."),
("c3", "It lost fifty-seven million dollars, then ninety-two million."),
("c4", "By late twenty thirteen, it had fifteen million dollars left, and was burning up to two million a week."),
("c5", "That is when the big new money came in."),
("c6", "One investor was shown a projected profit, for twenty fifteen, of two hundred and thirty million dollars."),
("c7", "Another was told of two hundred million dollars in revenue from the Defence Department."),
("c8", "What did Theranos actually report to the tax office for twenty fifteen?"),
("c9", "Income of about one point nine million dollars."),
("c10", "The appeals court called the promise nothing more than a mirage."),
("c11", "Put the two numbers side by side. A promised profit of two hundred and thirty million. A real income of under two million."),
("c12", "That gap is what the case was about. Not a bad bet on a new technology. What investors were told."),
("c13", "So far: a machine that ran twelve tests, demos that tested nothing, and money running out."),
("c14", "The next question is the one every fraud case turns on. Who knew, and what were they told?"),
# ACT 4 — THE VERDICT
("d1", "In twenty fifteen, a reporter at the Wall Street Journal starts asking questions."),
("d2", "One of the sources is a young Theranos employee, Tyler Shultz."),
("d2b", "His grandfather, the former Secretary of State George Shultz, sat on her board."),
("d2c", "Tyler told his grandfather the tests didn't work. His grandfather stood by Holmes."),
("d3", "Within three years, the company is gone."),
("d4", "In March twenty eighteen, the S-E-C charges Holmes with what it calls a massive fraud."),
("d4b", "It says more than seven hundred million dollars were raised on exaggerated claims."),
("d4c", "She settles without admitting or denying it. A five hundred thousand dollar penalty, and she gives up control of the company."),
("d5", "Three months later, federal prosecutors indict her, and her former business partner, Sunny Balwani."),
("d6", "January, twenty twenty-two. The jury finds Holmes guilty on four counts of defrauding investors."),
("d7", "On the charges about patients, she is acquitted."),
("d8", "The sentence: eleven years and three months. And four hundred and fifty-two million dollars to pay back."),
("d8b", "Most of that goes to twelve investors. About fifty-four million goes to Walgreens and Safeway."),
("d9", "Balwani gets almost thirteen years."),
("d10", "Her appeal fails. In twenty twenty-five, the appeals court calls the company's claims half-truths and outright lies."),
("d10b", "Balwani has now asked the Supreme Court to take his case. Holmes is not part of that petition."),
# ACT 5 — WHAT SHE SAYS NOW
("e1", "So why is everyone talking about her again?", T),
("e2", "This autumn, a documentary came out in cinemas. You Can See Everything."),
("e3", "It was filmed at her home, in the weeks before she went to prison."),
("e3b", "Thirty-four days of cameras inside the house. Her husband. Their two young children."),
("e3c", "It premiered in September, at the Telluride festival, and reached cinemas in October."),
("e4", "In it, she says she never lied. That she always said what she believed."),
("e5", "The film shows a mother, a family, and a woman who still believes in the idea."),
("e6", "What it doesn't put in front of you is the evidence. The twelve tests. The null protocol. The logos."),
("e7", "Tyler Shultz, the whistleblower, has said she is still lying. That is his view."),
("e7b", "Several critics make a narrower point. The film is a portrait. It is not a retrial."),
("e8", "The verdict isn't a view. It was upheld on appeal.", T),
("e9", "And there is one more scene. Her husband, Billy Evans, has his own blood testing start-up."),
("e10", "In the film, he calls it Theranos two point oh."),
("e11", "His company says Holmes has nothing to do with it."),
# ACT 6 — WHERE IT STANDS
("f1", "Here is where it stands.", T),
("f2", "In March this year, the judge cut her sentence by a year, under a rule for first-time offenders."),
("f3", "He wrote that this does not diminish the enormity of her crimes."),
("f4", "Prosecutors had objected. They said she had never accepted responsibility for the fraud."),
("f5", "Her projected release date is now February, twenty thirty."),
("f6", "She is due to move to a halfway house in Austin, Texas, in August, twenty twenty-seven."),
("f7", "She has also asked the president to commute her sentence."),
("f8", "As of the date this video was made, that request is still pending."),
("f9", "Her post online was short. This is not over."),
("f10", "Meanwhile, the money. A judge ordered four hundred and fifty-two million dollars in restitution."),
("f11", "Prosecutors told the court she had paid back very little of it."),
# CLOSE
("k1", "A drop of blood is a small thing. But it carries a lot of trust."),
("k2", "Patients trusted the result. Investors trusted the numbers. A jury looked at both."),
("k3", "You can watch the film. You can also read the record."),
("k4", "None of this is medical or financial advice. Sources are in the description."),
("k5", "I'm Thomas Archer. This is Siphon Files.", T),
]

os.makedirs("sound/ep011", exist_ok=True)
rows = [{"id": x[0], "text": x[1], "thomas": len(x) > 2} for x in L]
json.dump(rows, open("sound/ep011/ep011_lines.json", "w"), indent=1, ensure_ascii=False)
n = len(rows)
for k in range(3):
    part = rows[k * n // 3:(k + 1) * n // 3]
    json.dump(part, open(f"sound/ep011/ep011_lines_p{k+1}.json", "w"), indent=1, ensure_ascii=False)
w = sum(len(r["text"].split()) for r in rows)
th = [r for r in rows if r["thomas"]]
print(n, "lines,", w, "words, ~%.1f min at 190 wpm;" % (w / 190), len(th), "Thomas lines")
for r in th:
    print(" ", r["id"], len(r["text"].split()), r["text"])
for r in rows:
    if len(r["text"].split()) > 16:
        print("  2 shots:", r["id"], len(r["text"].split()))
