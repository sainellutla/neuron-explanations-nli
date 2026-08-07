# Task 7 LLM NLI Evaluation Results

- **Model:** phi3:mini (served via Ollama, CPU-only)
- **Examples:** 150
- **Accuracy:** 0.7600 (114/150)
- **Parse failures (scored incorrect):** 0
- **Regex-fallback parses:** 0
- **Request errors (scored incorrect):** 0
- **Generated:** 2026-08-07T09:18:14

---

## Dev idx 9 — gt=entailment

**Premise:** Two young boys of opposing teams play football , while wearing full protection uniforms and helmets .
**Hypothesis:** boys play football

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.45 s

---

## Dev idx 53 — gt=entailment

**Premise:** A man in a black shirt is playing golf outside .
**Hypothesis:** The man wearing the black shirt plays a game of golf .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.2 s

---

## Dev idx 107 — gt=contradiction

**Premise:** A lady sitting on a bench that is against a building and under a poster of a man in a uniform waving .
**Hypothesis:** Nobody is sitting

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.95 s

---

## Dev idx 189 — gt=contradiction

**Premise:** Girl plays with colorful letters on the floor .
**Hypothesis:** The girl is playing a video game in the bath .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.58 s

---

## Dev idx 416 — gt=entailment

**Premise:** A person in a blue plaid shirt is writing on a chalkboard .
**Hypothesis:** The person is writing on the chalk board .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 7.5 s

---

## Dev idx 443 — gt=contradiction

**Premise:** Dog herding cows
**Hypothesis:** Cats are sleeping inside the room .

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.19 s

---

## Dev idx 498 — gt=entailment

**Premise:** Five people are sitting on horses at a rodeo .
**Hypothesis:** A group of people are sitting on horses .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.95 s

---

## Dev idx 530 — gt=contradiction

**Premise:** One woman with a dark coat on walking by herself in a city .
**Hypothesis:** The woman is standing in a building .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.45 s

---

## Dev idx 535 — gt=entailment

**Premise:** Two people embrace on the end of a dock .
**Hypothesis:** Two people are near the water .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.64 s

---

## Dev idx 724 — gt=neutral

**Premise:** A young woman seated at a table on what appears to be a backyard deck holds a toddler , giving him a toy or bottle of some sort , while smiling into the camera .
**Hypothesis:** She is the boy 's aunt .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.94 s

---

## Dev idx 767 — gt=entailment

**Premise:** A woman is riding a blue bicycle in a park .
**Hypothesis:** A woman cycling around in the park

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.34 s

---

## Dev idx 788 — gt=neutral

**Premise:** A woman wearing a white baseball cap purple coat holding a poster .
**Hypothesis:** A woman is holding a poster , rooting for her favorite team .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.62 s

---

## Dev idx 934 — gt=neutral

**Premise:** Two older men standing in front of a store of sorts .
**Hypothesis:** two older men prepare to enter a store

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 6.7 s

---

## Dev idx 1062 — gt=entailment

**Premise:** A guy singing on stage with a cool black shirt , while turning his microphone to the audience so they can sing along .
**Hypothesis:** A guy is singing on stage along with the audience .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.84 s

---

## Dev idx 1108 — gt=contradiction

**Premise:** Two girls are on a street sidewalk and one is sitting .
**Hypothesis:** the street is empty

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.59 s

---

## Dev idx 1165 — gt=contradiction

**Premise:** A child in shorts throws a snowball at a mountain .
**Hypothesis:** The kid is sleeping

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.16 s

---

## Dev idx 1195 — gt=neutral

**Premise:** A boy is posing next to his scooter .
**Hypothesis:** A boy just got a scooter for his birthday !

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.53 s

---

## Dev idx 1319 — gt=neutral

**Premise:** A welder is working outside by some concrete ruble
**Hypothesis:** The worker is fixing the concrete structure by welding it back together after the accident

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.36 s

---

## Dev idx 1335 — gt=contradiction

**Premise:** A boy wearing red crocs climbing a tree .
**Hypothesis:** A boy is milking a cow in the barn .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.08 s

---

## Dev idx 1456 — gt=neutral

**Premise:** A band is playing on a stage while a lady sings .
**Hypothesis:** The band 's lead singer performs .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.8 s

---

## Dev idx 1521 — gt=contradiction

**Premise:** Man walking in front of Queen and Portland Lofts and Condominiums .
**Hypothesis:** A man is lying down in the park .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.39 s

---

## Dev idx 1551 — gt=contradiction

**Premise:** Three sisters , barefoot in pink dresses and who range in age from preschool to teenager are pictured on a beach as they look out at the Ocean .
**Hypothesis:** Three sisters , barefoot in pink dresses and who range in age from preschool to 90

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 8.2 s

---

## Dev idx 1568 — gt=entailment

**Premise:** Four females wearing helments are riding on an ATV .
**Hypothesis:** Four women are driving an all terrain vehicle .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.16 s

---

## Dev idx 1617 — gt=neutral

**Premise:** A woman in a blue jacket is drinking tea from a cup .
**Hypothesis:** A woman wearing a blue jacket and black pants is drinking tea .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.31 s

---

## Dev idx 1687 — gt=neutral

**Premise:** Reflections of people walking in a big city .
**Hypothesis:** A group of workers walk to their downtown jobs .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.83 s

---

## Dev idx 1707 — gt=neutral

**Premise:** A woman wearing a pink dress with gold around the midsection is standing in between two rows of people at a banquet .
**Hypothesis:** A woman holding a plate is waiting in line for the food table .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 6.99 s

---

## Dev idx 1712 — gt=contradiction

**Premise:** A man smiles while he holds a newborn in a church pew .
**Hypothesis:** A woman sitting at church and holding a baby .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.12 s

---

## Dev idx 1778 — gt=entailment

**Premise:** A young man in jogging slacks is checking information on his mobile devise while listening to something on a crowded commuter rail car .
**Hypothesis:** The young man is looking at his mobile device .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.95 s

---

## Dev idx 1831 — gt=contradiction

**Premise:** A dog with big ears holds a ball in his mouth .
**Hypothesis:** The dog has small ears .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.67 s

---

## Dev idx 1860 — gt=contradiction

**Premise:** A man in a pink shirt is stealing an old couples bike , the possibility he is a loan shark collecting his dues are high .
**Hypothesis:** A couple is giving a man a bike as a gift .

**Raw LLM response:** `{
  "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 7.45 s

---

## Dev idx 1863 — gt=entailment

**Premise:** A girl in a green knit cap stands ready to push a sled , with a little boy behind her .
**Hypothesis:** A person in a green knit cap stands ready to push a sled , with a little boy behind her .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.95 s

---

## Dev idx 1912 — gt=contradiction

**Premise:** Three ladies wearing dresses are bent down in a muddy creek gathering green plants .
**Hypothesis:** Three females are on an airplane .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.86 s

---

## Dev idx 2081 — gt=neutral

**Premise:** A football player in a blue and yellow uniform is tackling another player in a white and gold uniform .
**Hypothesis:** The football game is the first of the season .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.95 s

---

## Dev idx 2304 — gt=neutral

**Premise:** A woman wearing a scarf , hat , and coat , holding a shopping bag is looking at her phone while standing in front of a store .
**Hypothesis:** The woman is texting her boyfriend .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.47 s

---

## Dev idx 2324 — gt=neutral

**Premise:** A woman in a green shirt and jeans throws a spear toward a target in the background painted with a carrot across a parking lot
**Hypothesis:** A woman participating in a spear throwing contest .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> WRONG
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.31 s

---

## Dev idx 2325 — gt=contradiction

**Premise:** A woman in a green shirt and jeans throws a spear toward a target in the background painted with a carrot across a parking lot
**Hypothesis:** A woman shooting a bow at a painted pumpkin target .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.44 s

---

## Dev idx 2378 — gt=contradiction

**Premise:** A Korean gentlemen kicks up his leg .
**Hypothesis:** A person stands on two feet .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 5.99 s

---

## Dev idx 2543 — gt=entailment

**Premise:** A dog carrying a stick in its mouth runs through a snow - covered field .
**Hypothesis:** A animal carried a stick through a snow covered field .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.86 s

---

## Dev idx 2586 — gt=contradiction

**Premise:** A man with glasses in a brown shirt talking while a man with glasses in a gray shirt listens .
**Hypothesis:** Two men in a canoe are about to tip it over .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.45 s

---

## Dev idx 2630 — gt=entailment

**Premise:** Two businessmen going to work .
**Hypothesis:** Two men go to work .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 6.12 s

---

## Dev idx 2654 — gt=neutral

**Premise:** A guy on a waterskiing board is doing a stunt .
**Hypothesis:** The guy is a pro waterskiier .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.67 s

---

## Dev idx 2661 — gt=neutral

**Premise:** There are two shadowy men standing along side a stream that runs through a paved courtyard in front of some stairs .
**Hypothesis:** Two men were waiting for someone to arrive .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.38 s

---

## Dev idx 2686 — gt=contradiction

**Premise:** Two orthodox Jews , one male , one female , are shown in traditional dress in a sidewalk scene .
**Hypothesis:** Two jews celebrate the jewish holiday indoors .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.17 s

---

## Dev idx 2704 — gt=entailment

**Premise:** Woman driving in a red convertible with another girl in the passenger seat and a guy in a suit in the backseat , driving past a group of people .
**Hypothesis:** There are three people driving in a convertible past other people .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.48 s

---

## Dev idx 2718 — gt=contradiction

**Premise:** A man wearing glasses is vacuuming an architects model .
**Hypothesis:** There is a man watching someone vacuumming

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.36 s

---

## Dev idx 2849 — gt=entailment

**Premise:** A man wearing a brown shirt and green pans is pulling a rickshaw down a street
**Hypothesis:** A man was pulling a rickshaw behind him .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 6.26 s

---

## Dev idx 2979 — gt=neutral

**Premise:** Two men performing in a music group .
**Hypothesis:** Two men are rapping .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 5.47 s

---

## Dev idx 3205 — gt=contradiction

**Premise:** A football team getting ready for the coin toss in a half empty stadium .
**Hypothesis:** The stadium was packed with people .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 6.56 s

---

## Dev idx 3312 — gt=entailment

**Premise:** In a Little League baseball game , the batter watches as the ball he has just hit flies off toward right field , with the catcher looking on .
**Hypothesis:** The batter watches the ball fly towards right field

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.5 s

---

## Dev idx 3313 — gt=entailment

**Premise:** Women standing at a podium with a crowd and building in the background .
**Hypothesis:** woman stands at podium

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.25 s

---

## Dev idx 3489 — gt=neutral

**Premise:** A guy in a robe sitting on the edge of a hot tub smiling .
**Hypothesis:** The man likes the hot tub .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.5 s

---

## Dev idx 3513 — gt=contradiction

**Premise:** A woman in orange performs with puppets while a little boy in a monkey costume walks by .
**Hypothesis:** The boy and the woman are stargazing through a telescope .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.14 s

---

## Dev idx 3541 — gt=entailment

**Premise:** A group of people walk down a pedestrian only street in Asia near large green trees and older brown buildings .
**Hypothesis:** A group of people walks past some trees and brown buildings .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 6.86 s

---

## Dev idx 3587 — gt=neutral

**Premise:** A woman in a blue coat walks in front of a sign with green men walking under the two words : berlin and kathmandu
**Hypothesis:** A woman is walking away from a building .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 6.84 s

---

## Dev idx 3642 — gt=entailment

**Premise:** Two men and three women are sitting at a rectangular wooden table drinking beer from glasses of various shapes .
**Hypothesis:** A small group of people having drinks .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.72 s

---

## Dev idx 3653 — gt=neutral

**Premise:** Children playing on a playground .
**Hypothesis:** Children are at recess during school .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.58 s

---

## Dev idx 3658 — gt=contradiction

**Premise:** A woman cutting fabric flowers in a market .
**Hypothesis:** A woman watches tv while waiting for customers .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.78 s

---

## Dev idx 3672 — gt=contradiction

**Premise:** An elder bearded man having a rest in a dilapidated building .
**Hypothesis:** The old man is dozing in the ancient ruin .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.44 s

---

## Dev idx 3718 — gt=contradiction

**Premise:** Two backpackers look at scenic mountains .
**Hypothesis:** Two guys are backpacking on Mars .

**Raw LLM response:** `{"label": "contradiction"}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.25 s

---

## Dev idx 3795 — gt=entailment

**Premise:** A girl and two boys are playing in water .
**Hypothesis:** The children are wet .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 5.56 s

---

## Dev idx 3814 — gt=contradiction

**Premise:** Two women and a younger girl laugh and converse in front of a green tent and blue microphone .
**Hypothesis:** Two women and a younger girl do n't laugh

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.66 s

---

## Dev idx 3874 — gt=entailment

**Premise:** There is a teen boy and a younger boy with the same shirts on in a room full of people .
**Hypothesis:** People are in a room .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.3 s

---

## Dev idx 3877 — gt=entailment

**Premise:** Skiiers are walking through the snow near the mountains .
**Hypothesis:** There are people in the snow .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 5.88 s

---

## Dev idx 4076 — gt=neutral

**Premise:** Three dogs racing on racetrack
**Hypothesis:** Three dogs chase after a rabbit on the racetrack .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.41 s

---

## Dev idx 4078 — gt=contradiction

**Premise:** A sitting man is spraying a squirt bottle at a pedestrian while holding an umbrella over his head .
**Hypothesis:** A man reads the paper .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.53 s

---

## Dev idx 4106 — gt=neutral

**Premise:** A band playing with fans watching .
**Hypothesis:** Fans watch a hard rock band play

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.36 s

---

## Dev idx 4186 — gt=contradiction

**Premise:** Toddler walking along path .
**Hypothesis:** toddler is asleep

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.45 s

---

## Dev idx 4378 — gt=entailment

**Premise:** A model is standing next too a blue jeep .
**Hypothesis:** The jeep is blue .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 5.7 s

---

## Dev idx 4389 — gt=neutral

**Premise:** A man in a white t - shirt and blue shorts is rock climbing up a sheer face
**Hypothesis:** A man is climbing Mt Everest .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.24 s

---

## Dev idx 4407 — gt=contradiction

**Premise:** Three children , two boys and one girl , are standing behind bars with their mouths open like they are screaming .
**Hypothesis:** The bars are made of jelly beans

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.44 s

---

## Dev idx 4413 — gt=neutral

**Premise:** Sidewalk flower cart vendor .
**Hypothesis:** Tulip vendor by the curb .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.41 s

---

## Dev idx 4449 — gt=contradiction

**Premise:** An old woman is haggling over goods at the local market .
**Hypothesis:** woman sitting in a cafe

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.86 s

---

## Dev idx 4452 — gt=contradiction

**Premise:** A frightened boy is carrying a hammer , ready to defend himself .
**Hypothesis:** The boy is swimming in the ocean .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.25 s

---

## Dev idx 4465 — gt=contradiction

**Premise:** A man in a blue shirt and blue jeans rides a dark brown horse with white feet at the rodeo .
**Hypothesis:** a man rides a bike

**Raw LLM response:** `{
   "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.55 s

---

## Dev idx 4502 — gt=neutral

**Premise:** A guy pointing at a giant Blackberry .
**Hypothesis:** A man pointing to a display he just put up .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.8 s

---

## Dev idx 4588 — gt=entailment

**Premise:** A man in a white shirt riding a bike down the pavement .
**Hypothesis:** A man is in a white shirt .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.8 s

---

## Dev idx 4636 — gt=neutral

**Premise:** One woman walking across the street , another on sidewalk .
**Hypothesis:** Women separate after lunch .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.0 s

---

## Dev idx 4638 — gt=contradiction

**Premise:** One woman walking across the street , another on sidewalk .
**Hypothesis:** Men are napping .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 4.8 s

---

## Dev idx 4641 — gt=neutral

**Premise:** A family sits on a bench near a beach .
**Hypothesis:** A family is eating lunch while eating on a bench .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 6.41 s

---

## Dev idx 4828 — gt=entailment

**Premise:** a boy and girl hold hands walking down a railroad track
**Hypothesis:** The boy and girl are outside .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 5.98 s

---

## Dev idx 4890 — gt=entailment

**Premise:** A short - haired man in a pink striped shirt is turned away from the camera while holding a tray carrying a number of glasses , while a frizzy - haired woman looks on .
**Hypothesis:** A person with hair

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.45 s

---

## Dev idx 4895 — gt=neutral

**Premise:** An old woman drinking water in a yellow room
**Hypothesis:** A n old woman is waitng for someone in a yellow room .

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 5.67 s

---

## Dev idx 4976 — gt=entailment

**Premise:** Several people , including a boy in a striped shirt walk on a concrete path away from a body of water .
**Hypothesis:** People are walking outside .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.77 s

---

## Dev idx 5243 — gt=contradiction

**Premise:** A woman in a brown shirt and a man in a hat cross the street .
**Hypothesis:** A man and woman are walking down the hallway of their house .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.8 s

---

## Dev idx 5257 — gt=contradiction

**Premise:** Two men look down at another man standing on an unfinished walkway .
**Hypothesis:** Two women look down at a finished walkway .

**Raw LLM response:** `{
   "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.38 s

---

## Dev idx 5401 — gt=entailment

**Premise:** These children are romping around on the leaf covered ground .
**Hypothesis:** There are children outdoors .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.44 s

---

## Dev idx 5404 — gt=neutral

**Premise:** A person in a gray shirt doles a substance into cups on a green tray while a woman in a seafoam green sweater on their left squirts a liquid into a bucket .
**Hypothesis:** workers serve a meal

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.64 s

---

## Dev idx 5608 — gt=contradiction

**Premise:** A girl is playing the keyboard with her band .
**Hypothesis:** A woman is watching a concert .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.42 s

---

## Dev idx 5668 — gt=contradiction

**Premise:** A man in a leather jacket with the collar popped kisses the neck of a woman in a gray coat wearing a white scarf .
**Hypothesis:** two men smooch

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.45 s

---

## Dev idx 5669 — gt=entailment

**Premise:** A man in a leather jacket with the collar popped kisses the neck of a woman in a gray coat wearing a white scarf .
**Hypothesis:** a guy with a jacket kisses a woman with a scarf

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 5.86 s

---

## Dev idx 5731 — gt=neutral

**Premise:** A guitarist performs on stage .
**Hypothesis:** The stage is high .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.2 s

---

## Dev idx 5916 — gt=entailment

**Premise:** A man standing a busy European town square with a tall placard sign printed with biblical phrases .
**Hypothesis:** A person holding religious information is in the main location of an urban center .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 8.02 s

---

## Dev idx 5980 — gt=neutral

**Premise:** Two teen girls relax on a black futon .
**Hypothesis:** Two young girls are sitting inside .

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 5.76 s

---

## Dev idx 6025 — gt=neutral

**Premise:** A brown dog in running on grass .
**Hypothesis:** A dog is playing at the park

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.53 s

---

## Dev idx 6030 — gt=contradiction

**Premise:** Three dogs drinking water at a public spigot .
**Hypothesis:** Three dogs run through the arctic .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.59 s

---

## Dev idx 6077 — gt=entailment

**Premise:** A man who has a gray beard and gray hair laughs while wearing a purple shirt .
**Hypothesis:** A man is cheerful .

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.28 s

---

## Dev idx 6165 — gt=entailment

**Premise:** A child in a red jacket , waist deep in a pit on the beach .
**Hypothesis:** A child on the beach

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.62 s

---

## Dev idx 6226 — gt=entailment

**Premise:** A person wearing sunglasses , a visor , and a British flag is carrying 6 Heineken bottles .
**Hypothesis:** the man with sunglasses and a flag has beer bottles .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 7.78 s

---

## Dev idx 6302 — gt=entailment

**Premise:** A football player in a blue " Rams " jersey runs with a football on a field , as another player in a white jersey falls in an attempt to tackle him .
**Hypothesis:** The football players are on a field

**Raw LLM response:** `{
   "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 8.39 s

---

## Dev idx 6317 — gt=contradiction

**Premise:** Two men working on something in a shop .
**Hypothesis:** Two boys are milking a milk cart .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.69 s

---

## Dev idx 6325 — gt=contradiction

**Premise:** Two people are walking towards a wooded building .
**Hypothesis:** The building is walking toward the men .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 7.2 s

---

## Dev idx 6330 — gt=neutral

**Premise:** several people standing below a clock tower with two clock faces .
**Hypothesis:** several people are next to a building

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 6.73 s

---

## Dev idx 6356 — gt=neutral

**Premise:** An elderly woman in a crowd pushing a wheelchair .
**Hypothesis:** There is a 67 year old woman in a crowd .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.33 s

---

## Dev idx 6410 — gt=entailment

**Premise:** A woman is riding a horse along a track .
**Hypothesis:** A woman is riding a horse .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.83 s

---

## Dev idx 6590 — gt=entailment

**Premise:** A group of kids listening to their band instructor , and reading music off their papers .
**Hypothesis:** There is a group of kids .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.81 s

---

## Dev idx 6652 — gt=contradiction

**Premise:** A tent advertising Surfer Magazine for the 25th annual Longboard Classic on the beach surrounded by palm trees .
**Hypothesis:** The tent is advertising free flu vaccinations .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.48 s

---

## Dev idx 6682 — gt=entailment

**Premise:** A man inspects the uniform of a figure in some East Asian country .
**Hypothesis:** Someone is wearing a uniform

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.56 s

---

## Dev idx 6985 — gt=neutral

**Premise:** a man plays his guitar on the street .
**Hypothesis:** The man is begging for money on the street .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.22 s

---

## Dev idx 7024 — gt=neutral

**Premise:** Two little Asian kids are dressed warmly in colorful jackets while standing on the playground .
**Hypothesis:** It is cold outside .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 7.62 s

---

## Dev idx 7028 — gt=neutral

**Premise:** A woman in a tan dress is tending to her wares in the market .
**Hypothesis:** The woman is selling pies .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 7.62 s

---

## Dev idx 7036 — gt=neutral

**Premise:** A gentleman in a black shirt and cap sits under a wavy wooden roof in an outdoor cafeteria setting .
**Hypothesis:** A tall man in a cap

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 8.03 s

---

## Dev idx 7131 — gt=contradiction

**Premise:** Several children are standing in a house looking out the window .
**Hypothesis:** some kids are sitting around playing videogames

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.2 s

---

## Dev idx 7237 — gt=neutral

**Premise:** Many people have painted faces at night .
**Hypothesis:** The people are wearing costumes .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 6.39 s

---

## Dev idx 7477 — gt=entailment

**Premise:** A man is putting on a yellow necktie while another man stands to his right side watching him .
**Hypothesis:** a man puts on a tie

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 7.56 s

---

## Dev idx 7550 — gt=entailment

**Premise:** A group of people wearing skydiving outfits .
**Hypothesis:** There are people dressed in outfits ready to go skydiving .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 7.24 s

---

## Dev idx 7555 — gt=contradiction

**Premise:** Several people with parachutes are overlooking a beautiful view of fields and hills .
**Hypothesis:** Several people mow the grass .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.08 s

---

## Dev idx 7641 — gt=entailment

**Premise:** Two kids standing beside a snowman .
**Hypothesis:** Some children play in the snow .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 6.36 s

---

## Dev idx 7651 — gt=contradiction

**Premise:** Woman with headscarf and girl in red costume dress walk through urban area .
**Hypothesis:** The woman is out in a field .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 7.16 s

---

## Dev idx 7698 — gt=contradiction

**Premise:** A goalie braces himself for the ball that 's coming his way .
**Hypothesis:** A baseball player swinging at a pitch .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 7.05 s

---

## Dev idx 7796 — gt=contradiction

**Premise:** A sumo wrestler accepting an award .
**Hypothesis:** A wrestler is dead .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.2 s

---

## Dev idx 8140 — gt=neutral

**Premise:** A lady wearing a red and white polka dot swim cap is swimming in a pool .
**Hypothesis:** Woman practices for a swim meet in a local pool .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.56 s

---

## Dev idx 8221 — gt=neutral

**Premise:** A man sits as a man behind him washes a bus .
**Hypothesis:** The boss is showing a man how to wash the bus while the worker relaxes and enjoys his duplicity .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.78 s

---

## Dev idx 8315 — gt=neutral

**Premise:** The lady carrying the big bag is walking under the trees in bloom .
**Hypothesis:** A lady is carrying a big bag of flowers .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (wrong)
**Time taken:** 6.98 s

---

## Dev idx 8337 — gt=contradiction

**Premise:** A baby in a bathrobe waits for his shower .
**Hypothesis:** A baby is having his diaper changed .

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.08 s

---

## Dev idx 8418 — gt=neutral

**Premise:** A little girl in a pink Dora shirt with a pink hat on and a pink lei around her neck is cleaning some rocks with a toothbrush in a white plastic tub .
**Hypothesis:** The girl has brown hair .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 8.55 s

---

## Dev idx 8456 — gt=contradiction

**Premise:** A group of men in fatigues eat at a fast food restaurant .
**Hypothesis:** There is a group of women .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.97 s

---

## Dev idx 8490 — gt=neutral

**Premise:** A schoolgirl wearing a white dress , blue - striped knee socks , a blue tie , and braids , smiles in front of a line of her classmates .
**Hypothesis:** A line of schoolchildren preparing to board a bus after their field trip .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 9.17 s

---

## Dev idx 8815 — gt=entailment

**Premise:** A woman wearing a blue hairnet and apron talks over her shoulder as she grasps a plastic pitcher .
**Hypothesis:** A woman is wearing a hairnet .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 8.58 s

---

## Dev idx 8835 — gt=entailment

**Premise:** A woman in a dark blue , and white sweater , walks with her son , down a street .
**Hypothesis:** A woman and her son walking .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.55 s

---

## Dev idx 8897 — gt=contradiction

**Premise:** A racing motorcycle rider has fallen off his bike and is sliding on the ground while another rider is driving behind .
**Hypothesis:** The rider is swimming in the middle of the ocean .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 8.22 s

---

## Dev idx 8932 — gt=entailment

**Premise:** A young girl throws sand toward the ocean .
**Hypothesis:** The girl is tossing sand into the ocean

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 6.53 s

---

## Dev idx 8944 — gt=contradiction

**Premise:** Three people on a beach .
**Hypothesis:** The people are asleep in their bedroom .

**Raw LLM response:** `{
    "label": "contradiction"
}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.17 s

---

## Dev idx 8977 — gt=entailment

**Premise:** A man and a woman stare at the skyline .
**Hypothesis:** The two people are looking outside .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.22 s

---

## Dev idx 8984 — gt=neutral

**Premise:** A lady dances in a polka dot dress and a head of flowers with a fan clasped in her hand while others are looking in a different direction with two men holding onto a ladder and others discussing .
**Hypothesis:** A woman dances while a group of people purposely ignore her .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> WRONG
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 8.44 s

---

## Dev idx 9076 — gt=neutral

**Premise:** A small group of young black men , some in traditional African dress , are assembled outdoors .
**Hypothesis:** They are performing a religious ceremony .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.53 s

---

## Dev idx 9084 — gt=neutral

**Premise:** A busy kitchen preparing for the afternoon rush .
**Hypothesis:** They are making lunch .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (wrong)
**Time taken:** 5.94 s

---

## Dev idx 9195 — gt=entailment

**Premise:** A man wearing a horned hat poses for a picture .
**Hypothesis:** A man wearing a horned hat poses for a photograph

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 6.48 s

---

## Dev idx 9215 — gt=neutral

**Premise:** Two children feeding horses through a fence .
**Hypothesis:** Children are feeding a horse getting ready to ride them .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.27 s

---

## Dev idx 9277 — gt=neutral

**Premise:** A woman lies on a bed with a red , orange , and blue striped comforter crumpled up next to her .
**Hypothesis:** A woman wakes up .

**Raw LLM response:** `{
   "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.89 s

---

## Dev idx 9347 — gt=neutral

**Premise:** A man in a light colored uniform is outside an Asian restaurant cleaning the display window which features exotic foods hanging on hooks .
**Hypothesis:** A man has a light blue colored uniform .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 7.3 s

---

## Dev idx 9349 — gt=neutral

**Premise:** Young man engraves Arabic writing into a stone .
**Hypothesis:** Young man is engraving into a stone while his family looks on .

**Raw LLM response:** `{"label":"neutral"}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.06 s

---

## Dev idx 9445 — gt=contradiction

**Premise:** A group of people in white sports outfits are gathered together while one of them performs a dance .
**Hypothesis:** A group of people are gathered to cook chicken on the grill .

**Raw LLM response:** `{"label": "contradiction"}`
**Parsed label:** contradiction (method: json_schema) -> CORRECT
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.72 s

---

## Dev idx 9612 — gt=neutral

**Premise:** The lady wearing a red coat is giving a speech .
**Hypothesis:** Lady give a speech in the House of Representatives .

**Raw LLM response:** `{
  "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.3 s

---

## Dev idx 9714 — gt=contradiction

**Premise:** A crowd of people are surrounding a street performance , there are buildings in the background .
**Hypothesis:** A crowd of people are riding a train

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.45 s

---

## Dev idx 9731 — gt=contradiction

**Premise:** A man speaking to a woman with a stroller in a room with several dinners .
**Hypothesis:** the man is black

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** neutral (wrong)
**Time taken:** 6.33 s

---

## Dev idx 9808 — gt=entailment

**Premise:** Lonely woman eats alone again , chatting with her internet boyfriend at a diner .
**Hypothesis:** A woman is eating at a diner .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 7.09 s

---

## Dev idx 9828 — gt=entailment

**Premise:** City workers in bright yellow and green safety suits haul a stack of traffic cones through the snow and past the tree trunk .
**Hypothesis:** City workers are moving traffic cones through the snow .

**Raw LLM response:** `{
    "label": "entailment"
}`
**Parsed label:** entailment (method: json_schema) -> CORRECT
**LSTM prediction (reference):** entailment (correct)
**Time taken:** 8.03 s

---

## Dev idx 9920 — gt=contradiction

**Premise:** Two guys sitting in a room with green and white curtain .
**Hypothesis:** Two guys are playing golf .

**Raw LLM response:** `{"label": "neutral"}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 5.5 s

---

## Dev idx 9928 — gt=neutral

**Premise:** During this vacation children enjoying their games at the park .
**Hypothesis:** The park is crowded

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> CORRECT
**LSTM prediction (reference):** neutral (correct)
**Time taken:** 6.17 s

---

## Dev idx 9970 — gt=contradiction

**Premise:** People are waiting in line by a food vendor .
**Hypothesis:** People sit and wait for their orders at a nice sit down restaurant .

**Raw LLM response:** `{
    "label": "neutral"
}`
**Parsed label:** neutral (method: json_schema) -> WRONG
**LSTM prediction (reference):** contradiction (correct)
**Time taken:** 6.55 s

---
