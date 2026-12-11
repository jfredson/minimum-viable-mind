# Damasio's feeling-based theory: a blind second screen of the seven searches, 2026-12-10

*For the verify entry `v-dam-prediction-search-2026-11-21`, under John's go of 2026-12-10 ("Yes, up to $2"). The second screener (Gemini 4 Carbon) got the method's own screening rule (step 2 of `data/tracker/searches-2026-11-21.toml`, fixed before any search ran), each prediction with its test wording, and the same results in the same order, titles and abstracts only. It did not get the first screener's calls. Script: `scripts/tracker_second_screen.py`; raw answers: `data/tracker/second-screen/`. Cost about $0.81 for the seven calls.*

## Result

The two screens agree on whether a result qualifies for 265 of 268 rows.

- **Nothing qualifying was passed over.** The second screener found no qualifying result that the first screener had skipped, and it agrees with every one of the first screener's borderline skips.
- **It rejects three of the four studies the first screener took**, each as new data measuring something other than what the test names (code B). The fourth, `yacawych-2026` (`dam-nonneural`), it agrees qualifies.

| prediction | row | study | first | second | the second screener's reason |
|---|---|---|---|---|---|
| `dam-feeling-required` | 3 | 42901374 | taken | B | Borderline: this study measures respiratory sensations in conscious patients lacking central CO2 chemosensitivity, but they only lack a specific chemoreflex (and actually retain unpleasant breathing feelings) rather than having feelings of the body's state broadly abolished. |
| `dam-insula` | 31 | 38838083 | taken | B | Borderline: this study performs bilateral excitotoxic lesions of the insular cortex in rats and shows abolished conditioned taste/place avoidance to ethanol's adverse interoceptive effects, which touches on bodily feelings after bilateral insula loss, though animal conditioning is not human self-report and observer ratings of complete insula loss. |
| `dam-nonneural` | 9 | 42742987 | taken | qualifies | Borderline: manipulates GLP1R receptor signalling (blocking/restoring chemical sensing of circulating agonists vs silencing neuronal signalling) specifically in the area postrema (no BBB) versus NTS in mice and measures aversive/nausea-like and satiation responses. |
| `dam-nss` | 11 | 31689490 | taken | B | This study measures non-synaptic cross-depolarization in the rat dorsal root ganglion rather than the vagus nerve (mentioning the vagal nodose ganglion only by reference to prior literature). |

## What the test wording says, against each rejected study

- `dam-feeling-required` (Bret 2026): the test's counter-case needs feelings of the body's state absent "by validated measures (no felt hunger, thirst, pain or bodily well-being)". The patients lack one sensing channel (carbon dioxide) and still feel their breathing as unpleasant.
- `dam-insula` (Mukherjee 2024): the test names "a person with complete loss of both insulae", judged "by self-report and by observers' ratings". The study is in rats, measuring learned avoidance.
- `dam-nss` (Carvalho 2019): the test names signalling "between body-sensing fibres of the vagus nerve in living animals". The study is in the dorsal root ganglion, beside the spinal cord.

The first screener's own rule of thumb (the screen file of 2026-11-21: "the thing the study measures has to be the thing the prediction's test names, not a neighbour of it") points the same way as the second screener on all three. Whether the three studies keep their places is John's call: no rule yet settles a split between two screeners.
