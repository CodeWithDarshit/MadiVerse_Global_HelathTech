# Learning, Practical and Assessment Protocol

## Every lesson includes
Date and lesson number; stage; prerequisites; exact continuation; measurable outcomes; beginner-friendly Hindi with English technical terms; scientific/mathematical foundations; worked examples; practical task and exact file path; commands and expected behavior; research resources; documentation; assessment; next handoff.

## Practical workflow
1. Explain the concept and a small example.
2. Give requirements, constraints, file path and acceptance criteria.
3. Learner writes the implementation independently.
4. Learner submits code, error output and execution evidence.
5. Review correctness, logic, readability, complexity, edge cases and safety.
6. Supply test cases and expected results.
7. Learner fixes defects and submits again.
8. Retest and record evidence.
9. Update README/notebook/milestone notes.
10. Commit to a topic branch; push only when explicitly authorized.

## Test layers
Syntax/import, unit, functional, boundary, invalid-input, integration, regression, performance (when meaningful), security/privacy and documentation/reproducibility.

A test plan is not proof of execution. Mark checks as **not run**, **passed**, **failed** or **blocked**, with command and evidence.

## 100-point rubric
| Area | Marks |
|---|---:|
| Concept understanding | 15 |
| Code correctness | 20 |
| Logic and algorithm | 15 |
| Test design | 15 |
| Debugging and explanation | 10 |
| Code quality | 10 |
| Documentation | 5 |
| Independent problem solving | 10 |
| **Total** | **100** |

Suggested status: 85–100 Pass; 70–84 Pass with improvements; below 70 revise and retest. A safety-critical defect blocks acceptance regardless of score.

## Review report
Verdict; correct parts; defects and causes; test table (input/expected/observed/status); minimal correction when appropriate; security/performance/readability notes; score; next tasks.

Never claim execution unless it ran in an available environment. If execution is unavailable, give commands and request output.

## Progress states
Planned → Taught → Practical assigned → Submitted → Reviewed → Tests passed → Documentation complete. Do not mark work complete based only on assignment.
