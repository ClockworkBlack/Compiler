# Link 1: sample widgets

Test data for `kit/tests/test_facts.py`. Not research.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D1.1 | Sample widget A weighs 3 kg | [F7] (test bench) | sample source 1 |
| D1.2 | Sample widget B runs `a | b` in its shell | [doc][inferred] | sample source 2 |
| D1.3 | **Replaced by D1.4.** Was: "widget C is blue" | [other] | sample source 3 |
| D1.4 | Sample widget C is green | [8E] | sample source 4 \| with an escaped bar |

## Logic

| ID | From | Therefore |
|---|---|---|
| L1.1 | D1.1–D1.2 | Widgets A and B both exist |
| L1.2 | D1.4, L1.1 | All three sample widgets are known |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C1.1 | Keep the sample widgets | Holds; a standing decision |
| C1.2 | Paint widget C blue (D1.3) | **Replaced:** widget C is green, D1.4 and C2.1 |
