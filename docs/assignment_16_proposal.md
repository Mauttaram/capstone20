Capstone Proposal: Which Drug Is Causing the Reaction in Leukemia Patients?

Research question

When a leukemia patient on several drugs at once has a bad reaction, can a model tell us which drug, or which pair of drugs, is the most likely cause?

Data

I plan to use the FDA's adverse event reports (FAERS), which are public and can be pulled through the openFDA site (open.fda.gov). Each report lists the patient's age and sex, the reactions, every drug the patient was taking, whether the reporter marked a drug as the suspect or just along for the ride, and the dates. I've already downloaded the reports where a drug was prescribed for leukemia, about 99,000 of them from 2004 through 2017. The reports also carry drug names and, for many drugs, the drug class. One limit I already know about: FAERS doesn't give exact dosing times, so I can't line up each dose against the moment the reaction started. I'll be upfront about that in the final write-up.

Techniques

First I'll clean things up in pandas. The reactions are already coded to standard medical terms, so I'll group them into broader categories, then keep only the drugs that show up often enough to learn anything from. Second, since these patients take many drugs together, I'll look at which drugs tend to travel as a pair using correlation and covariance tables. That should help me tell apart a drug that's in nearly every regimen anyway from one that really stands out when a reaction happens. Third, I'll run a logistic regression (the regression you use when the outcome is yes or no) with "had the reaction" as the outcome and the patient details and drugs as inputs. Each drug's coefficient shows how much it adds to the risk with the other drugs held fixed. I'll compare it against a decision tree and look at recall and precision instead of accuracy, because serious reactions are a small share of the reports.

Expected results

I expect a ranked list of the drugs most tied to each kind of serious reaction, plus a few combinations that look riskier together than either drug alone. Some of it will probably be what doctors already know, and I'm hoping a few findings are less obvious. I want to be clear that this shows association and not proof of cause, so the output is something to help a doctor narrow down suspects. It isn't meant to make the decision for them.

Why this matters

Leukemia patients are on a lot of medications at the same time. When something goes wrong, the care team has to figure out which drug is responsible, and that can take days of guesswork. If they stop the wrong drug, the real cause keeps doing damage and the patient loses a treatment they needed. If they wait too long, the reaction gets worse. I got into machine learning because of my niece, who had a serious reaction from toxicity while being treated for leukemia, and I watched how hard it was to pin down the cause. A tool that shortens that list of suspects could let hospitals respond faster and avoid changing treatments that are working. Without one, the guessing goes on, and the patients are the ones who pay for it.
