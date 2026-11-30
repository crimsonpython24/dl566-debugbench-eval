# debugbench_test_planner_programmer_tester_olmoe_k16

- dataset: **debugbench**, split: **test**, mode: **planner_programmer_tester**
- model: `/home/exouser/EMO/out/olmoe_hep_k16` (hf), samples/task: 1, temperature: 0.0
- tasks scored: 225 (evaluable tasks only)

| metric | value |
|---|---|
| pass@1 | 0.00% |
| output identical to buggy code | 0.00% |
| hit max_new_tokens | 100.00% |
| mean plan length (chars) | 87 |

**Outcome counts:** syntax_error 225

## Tester

The Tester wrote issues and test cases for the Programmer's program. Nothing was repaired afterwards, so they do not change pass@1. The expected outputs are predictions, judged here with the reference solution.

Issues: 225 written, 142 empty, mean length 149 chars.

| test blocks written | count |
|---|---|
| all | 975 |
| copy of an example shown in the prompt | 0 |
| not parseable as a test | 975 |
| repeat of an earlier block, or past the 3-test cap | 0 |
| **new tests kept** | **0** |
| ... expected output correct | 0 |
| ... expected output wrong | 0 |
| ... reference crashes on the input | 0 |
| ... the program passes, as written | 0 |
| ... expected output correct and the program passes | 0 |

| Tester prompts | count |
|---|---|
| all | 225 |
| no program to test | 0 |
| with at least one new test | 0 |
| with at least one correct new test | 0 |

| Tester's verdict on the program | program passes the scoring tests | program fails them |
|---|---|---|
| accepts (the program passes every new test) | 0 | 0 |
| rejects (the program fails a new test) | 0 | 0 |
| none (no new test) | 0 | 225 |

## By category

| category | tasks | pass@1 |
|---|---|---|
| logic error | 28 | 0.00% |
| multiple error | 111 | 0.00% |
| reference error | 37 | 0.00% |
| syntax error | 49 | 0.00% |

## By subtype

| subtype | tasks | pass@1 |
|---|---|---|
| condition error | 7 | 0.00% |
| double | 37 | 0.00% |
| faulty indexing | 11 | 0.00% |
| illegal comment | 10 | 0.00% |
| illegal indentation | 11 | 0.00% |
| illegal keywords | 6 | 0.00% |
| missing colons | 4 | 0.00% |
| misused == or = | 11 | 0.00% |
| operation error | 11 | 0.00% |
| other error | 2 | 0.00% |
| quadruple | 37 | 0.00% |
| triple | 37 | 0.00% |
| unclosed parentheses | 3 | 0.00% |
| unclosed string | 10 | 0.00% |
| undefined methods | 10 | 0.00% |
| undefined objects | 10 | 0.00% |
| variable error | 8 | 0.00% |

## By level

| level | tasks | pass@1 |
|---|---|---|
| easy | 30 | 0.00% |
| hard | 82 | 0.00% |
| medium | 113 | 0.00% |

